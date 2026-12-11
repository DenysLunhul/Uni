import cats.Monoid

class Lab3Suite extends munit.FunSuite {

  test("findTour: known id gives Some, unknown gives None") {
    assertEquals(findTour(sampleTours, 1).map(_.destination), Some("Париж"))
    assertEquals(findTour(sampleTours, 99), None)
  }

  test("bookTour: success applies the discount from implicit config") {
    assertEquals(bookTour(sampleTours, 1, 2), Right(Booking(1, "Париж", 2, 2, 21600)))
  }

  test("bookTour: custom implicit config replaces the default one") {
    implicit val noDiscount: Config = Config(0)
    assertEquals(bookTour(sampleTours, 1, 2).map(_.total), Right(24000))
  }

  test("bookTour: each failure has its own error") {
    assertEquals(bookTour(sampleTours, 9, 1), Left(TourNotFound(9)))
    assertEquals(bookTour(sampleTours, 1, 0), Left(InvalidSeats(0)))
    assertEquals(bookTour(sampleTours, 2, 5), Left(NotEnoughSeats(5, 4)))
  }

  test("Summary monoid: identity and associativity") {
    val m = Monoid[Summary]
    val a = Summary(1, 2, 400)
    val b = Summary(2, 4, 900)
    val c = Summary(3, 1, 100)
    assertEquals(m.combine(m.empty, a), a)
    assertEquals(m.combine(a, m.empty), a)
    assertEquals(m.combine(m.combine(a, b), c), m.combine(a, m.combine(b, c)))
  }

  test("Logged: left identity") {
    val f = (n: Int) => Logged(n * 2, List("double"))
    assertEquals(Logged.pure(5).flatMap(f), f(5))
  }

  test("Logged: right identity") {
    val m = Logged(5, List("start"))
    assertEquals(m.flatMap(Logged.pure), m)
  }

  test("Logged: associativity") {
    val m = Logged(5, List("start"))
    val f = (n: Int) => Logged(n + 1, List("inc"))
    val g = (n: Int) => Logged(n * 3, List("triple"))
    assertEquals(m.flatMap(f).flatMap(g), m.flatMap(n => f(n).flatMap(g)))
  }

  test("bookWithLog: for-comprehension writes request and outcome to the log") {
    val result = bookWithLog(sampleTours, 2, 5)
    assertEquals(result.value, Left(NotEnoughSeats(5, 4)))
    assertEquals(result.log, List("запит: тур 2, місць 5", "відмова: NotEnoughSeats(5,4)"))
  }

  test("summarize and revenueByDestination aggregate the bookings") {
    val bookings = sampleRequests.flatMap((tourId, seats) => bookTour(sampleTours, tourId, seats).toOption)
    assertEquals(summarize(bookings), Summary(4, 9, 127350))
    assertEquals(revenueByDestination(bookings)("Париж"), 43200 + 21600)
  }

  test("RichInt: uah extension method") {
    assertEquals(500.uah, "500 грн")
  }
}
