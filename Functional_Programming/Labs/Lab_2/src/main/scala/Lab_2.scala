import scala.annotation.tailrec

@tailrec
def isPrime_ (num: Int, iter: Int): Boolean =
    if iter * iter > num then true
    else if num % iter == 0 then false
    else isPrime_(num, iter + 1)

def isPrime (num: Int): Boolean =
    num >=2 && isPrime_(num, 2)

def countPrime (nums: List[Int]): Int =
    nums.count(isPrime)



def squareAll (nums: List[Int]): List[Int] =
    nums.map(num => num * num)

val sumOfSquares: List[Int] => Int =
    squareAll andThen (_.sum)


@main def main(): Unit =
    println(countPrime(List(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)))
    println(sumOfSquares(List(1, 5, 19)))
