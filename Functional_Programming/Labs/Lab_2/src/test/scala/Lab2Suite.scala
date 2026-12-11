class Lab2Suite extends munit.FunSuite {

  test("isPrime: returns true for primes") {
    assert(List(2, 3, 5, 7, 13, 97, 7919).forall(isPrime))
  }

  test("isPrime: returns false for composite numbers") {
    assert(List(4, 6, 9, 25, 100).forall(n => !isPrime(n)))
  }

  test("isPrime: numbers below 2 are not prime") {
    assert(List(-7, 0, 1).forall(n => !isPrime(n)))
  }

  test("countPrime: counts primes in a mixed list") {
    assertEquals(countPrime(List(1, 2, 3, 4, 5, 6, 7)), 4)
  }

  test("countPrime: empty list gives 0") {
    assertEquals(countPrime(List()), 0)
  }

  test("countPrime: list without primes gives 0") {
    assertEquals(countPrime(List(-5, 0, 1, 4, 9)), 0)
  }

  test("sumOfSquares: sums squares of a list") {
    assertEquals(sumOfSquares(List(1, 2, 3)), 14)
  }

  test("sumOfSquares: empty list gives 0") {
    assertEquals(sumOfSquares(List()), 0)
  }

  test("sumOfSquares: handles negative numbers") {
    assertEquals(sumOfSquares(List(-2, 3)), 13)
  }
}
