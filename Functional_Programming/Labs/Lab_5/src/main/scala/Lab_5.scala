import org.apache.spark.sql.SparkSession
import org.apache.spark.sql.functions._

object Lab5 {
  val PaloAltoPostalCodes = Seq("94301", "94302", "94303", "94304", "94306")

  def minutes(column: String) = {
    val parts = split(col(column), ":")
    parts(0).cast("int") * 60 + parts(1).cast("int") + parts(2).cast("int") / 60.0
  }

  def main(args: Array[String]): Unit = {
    val Array(input, output) = args
    val spark = SparkSession.builder().appName("Palo Alto EV charging").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")

    val csv = spark.read.option("header", "true").csv(input)
    val raw = csv
      .withColumnRenamed(csv.columns.head, "Station Name")
      .filter(coalesce(col("Currency"), lit("USD")) === "USD" && col("Start Time Zone") =!= "UTC")
      .withColumn("station", regexp_replace(regexp_replace(trim(col("Station Name")), "PALO ALTO CA / ", ""), "# ", "#"))

    val sessions = raw
      .select(
        col("station"),
        col("User ID").as("driver_id"),
        try_to_timestamp(col("Start Date"), lit("M/d/yyyy H:mm")).as("start"),
        minutes("Total Duration (hh:mm:ss)").as("parked_min"),
        minutes("Charging Time (hh:mm:ss)").as("charging_min"),
        col("Energy (kWh)").cast("double").as("energy_kwh"),
        col("Fee").cast("double").as("fee_usd"),
        col("GHG Savings (kg)").cast("double").as("ghg_kg"))
      .filter(col("start").isNotNull)
      .withColumn("idle_min", greatest(col("parked_min") - col("charging_min"), lit(0.0)))
      .withColumn("month", date_format(col("start"), "yyyy-MM"))
      .withColumn("year", year(col("start")))
      .cache()

    val stations = raw
      .groupBy("station")
      .agg(
        mode(col("Address 1"), deterministic = true).as("address"),
        mode(col("Latitude").cast("double"), deterministic = true).as("latitude"),
        mode(col("Longitude").cast("double"), deterministic = true).as("longitude"),
        mode(col("Port Type"), deterministic = true).as("port_type"),
        mode(col("Plug Type"), deterministic = true).as("plug_type"))

    val drivers = raw
      .filter(col("User ID").isNotNull)
      .groupBy(col("User ID").as("driver_id"))
      .agg(mode(col("Driver Postal Code"), deterministic = true).as("postal_code"))
      .withColumn("driver_type",
        when(col("postal_code").isNull, "unknown")
          .when(col("postal_code").isin(PaloAltoPostalCodes: _*), "resident")
          .otherwise("visitor"))
      .join(
        sessions.groupBy("driver_id").agg(
          count("*").as("sessions"),
          round(sum("energy_kwh"), 1).as("energy_kwh"),
          round(sum("fee_usd"), 2).as("paid_usd"),
          min("start").as("first_visit"),
          max("start").as("last_visit")),
        "driver_id")

    val monthly = sessions
      .groupBy("month")
      .agg(
        count("*").as("sessions"),
        countDistinct("driver_id").as("drivers"),
        round(sum("energy_kwh"), 1).as("energy_kwh"),
        round(sum("fee_usd"), 2).as("revenue_usd"),
        round(sum("ghg_kg"), 1).as("ghg_saved_kg"))
      .orderBy("month")

    val stationUsage = sessions
      .groupBy("station")
      .agg(
        count("*").as("sessions"),
        round(sum("energy_kwh"), 1).as("energy_kwh"),
        round(sum("fee_usd"), 2).as("revenue_usd"),
        round(avg("charging_min"), 1).as("avg_charging_min"),
        round(avg("idle_min"), 1).as("avg_idle_min"),
        round(sum("idle_min") / sum("parked_min") * 100, 1).as("idle_share_pct"))
      .orderBy(desc("energy_kwh"))

    val feeStart = sessions.filter(col("fee_usd") > 0).agg(min("start")).first().getTimestamp(0)
    val feeEffect = sessions
      .filter(col("start") >= add_months(lit(feeStart), -12) && col("start") < add_months(lit(feeStart), 12))
      .withColumn("period", when(col("start") < lit(feeStart), "year before fee").otherwise("year after fee"))
      .groupBy("period")
      .agg(
        count("*").as("sessions"),
        countDistinct("driver_id").as("drivers"),
        round(avg("energy_kwh"), 2).as("avg_energy_kwh"),
        round(avg("charging_min"), 1).as("avg_charging_min"),
        round(avg("idle_min"), 1).as("avg_idle_min"),
        round(sum("fee_usd") / sum("energy_kwh"), 3).as("usd_per_kwh"))
      .orderBy(desc("period"))

    val hourlyLoad = sessions
      .groupBy(
        when(dayofweek(col("start")).isin(1, 7), "weekend").otherwise("weekday").as("day_type"),
        hour(col("start")).as("hour"))
      .agg(count("*").as("sessions"), round(avg("energy_kwh"), 2).as("avg_energy_kwh"))
      .orderBy("day_type", "hour")

    val driverTypes = drivers
      .groupBy("driver_type")
      .agg(
        count("*").as("drivers"),
        sum("sessions").as("sessions"),
        round(sum("energy_kwh"), 1).as("energy_kwh"),
        round(avg("sessions"), 1).as("sessions_per_driver"))
      .orderBy(desc("sessions"))

    sessions.write.mode("overwrite").partitionBy("year").parquet(s"$output/entities/sessions")
    stations.write.mode("overwrite").parquet(s"$output/entities/stations")
    drivers.write.mode("overwrite").parquet(s"$output/entities/drivers")

    for ((name, report) <- List(
      "monthly" -> monthly,
      "stations" -> stationUsage,
      "fee_effect" -> feeEffect,
      "hourly_load" -> hourlyLoad,
      "driver_types" -> driverTypes)) {
      report.coalesce(1).write.mode("overwrite").option("header", "true").csv(s"$output/reports/$name")
      println(name)
      report.show(12, truncate = false)
    }

    spark.stop()
  }
}
