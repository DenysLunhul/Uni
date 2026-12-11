import cats.Monoid

case class Tour(id: Int, destination: String, price: Int, seats: Int, flights: Int)

case class Booking(tourId: Int, destination: String, seats: Int, flights: Int, total: Int)

case class Config(discountPercent: Int)

trait BookingError
case class TourNotFound(id: Int) extends BookingError
case class InvalidSeats(seats: Int) extends BookingError
case class NotEnoughSeats(requested: Int, available: Int) extends BookingError

case class Summary(bookings: Int, flights: Int, revenue: Int)

object Summary:
    implicit val summaryMonoid: Monoid[Summary] = new Monoid[Summary]:
        def empty: Summary = Summary(0, 0, 0)
        def combine(x: Summary, y: Summary): Summary =
            Summary(x.bookings + y.bookings, x.flights + y.flights, x.revenue + y.revenue)

case class Logged[A](value: A, log: List[String]):
    def map[B](f: A => B): Logged[B] =
        Logged(f(value), log)

    def flatMap[B](f: A => Logged[B]): Logged[B] =
        val next = f(value)
        Logged(next.value, log ++ next.log)

object Logged:
    def pure[A](value: A): Logged[A] =
        Logged(value, Nil)

    def write(message: String): Logged[Unit] =
        Logged((), List(message))

implicit val defaultConfig: Config = Config(discountPercent = 10)

implicit class RichInt(val amount: Int):
    def uah: String = s"$amount грн"

def findTour(tours: Map[Int, Tour], id: Int): Option[Tour] =
    tours.get(id)

def bookTour(tours: Map[Int, Tour], tourId: Int, seats: Int)(implicit config: Config): Either[BookingError, Booking] =
    for
        tour <- findTour(tours, tourId).toRight(TourNotFound(tourId))
        _ <- Either.cond(seats > 0, (), InvalidSeats(seats))
        _ <- Either.cond(tour.seats >= seats, (), NotEnoughSeats(seats, tour.seats))
    yield Booking(tour.id, tour.destination, seats, tour.flights,
        tour.price * seats * (100 - config.discountPercent) / 100)

def describe(result: Either[BookingError, Booking]): String =
    result match
        case Left(error) => s"відмова: $error"
        case Right(booking) => s"успіх: ${booking.total.uah}"

def bookWithLog(tours: Map[Int, Tour], tourId: Int, seats: Int)(implicit config: Config): Logged[Either[BookingError, Booking]] =
    for
        _ <- Logged.write(s"запит: тур $tourId, місць $seats")
        result = bookTour(tours, tourId, seats)
        _ <- Logged.write(describe(result))
    yield result

def summarize(bookings: List[Booking]): Summary =
    Monoid[Summary].combineAll(bookings.map(b => Summary(1, b.flights, b.total)))

def revenueByDestination(bookings: List[Booking]): Map[String, Int] =
    bookings.groupBy(_.destination).map((destination, list) => destination -> list.foldLeft(0)(_ + _.total))

val sampleTours: Map[Int, Tour] = Map(
    1 -> Tour(1, "Париж", 12000, 6, 2),
    2 -> Tour(2, "Рим", 9500, 4, 2),
    3 -> Tour(3, "Нью-Йорк", 30000, 2, 3))

val sampleRequests: List[(Int, Int)] = List((1, 4), (2, 1), (3, 2), (2, 5), (9, 1), (1, 0), (1, 2))

@main def main(): Unit =
    val results = sampleRequests.map((tourId, seats) => bookWithLog(sampleTours, tourId, seats))
    val bookings = results.flatMap(_.value.toOption)
    val large = bookings.filter(_.seats >= 3)

    println("Журнал операцій:")
    results.flatMap(_.log).foreach(line => println(s"  $line"))
    println(s"Підсумок: ${summarize(bookings)}")
    println(s"Виручка за напрямками: ${revenueByDestination(bookings)}")
    println(s"Бронювання від 3 місць: ${large.map(_.destination)}")
