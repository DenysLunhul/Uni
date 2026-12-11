scalaVersion := "2.13.18"

libraryDependencies += "org.apache.spark" %% "spark-sql" % "4.2.1" % Provided

javacOptions ++= Seq("--release", "17")
scalacOptions ++= Seq("-release", "17")

Compile / packageBin / artifactPath := baseDirectory.value / "app" / "lab5.jar"
