import scala.concurrent.ExecutionContext.Implicits.global
import scala.concurrent.duration.*
import scala.concurrent.{Await, Future}

object Simplified {

  trait Functor[F[_]] {
    def map[A, B](fa: F[A])(f: A => B): F[B]

    def lift[A, B](f: A => B): F[A] => F[B] =
      fa => map(fa)(f)

    def as[A, B](fa: F[A], b: B): F[B] =
      map(fa)(_ => b)

    def void[A](fa: F[A]): F[Unit] = as(fa, ())
  }

  trait Applicative[F[_]] extends Functor[F] {
    def pure[A](a: A): F[A]

    def ap[A, B](ff: F[A => B])(fa: F[A]): F[B]

    def product[A, B](fa: F[A], fb: F[B]): F[(A, B)] =
      ap(map(fa)(a => (b: B) => (a, b)))(fb)

    def map[A, B](fa: F[A])(f: A => B): F[B] =
      ap(pure(f))(fa)
  }

  trait Monad[F[_]] extends Applicative[F] {
    def flatMap[A, B](fa: F[A])(f: A => F[B]): F[B]

    def tailRecM[A, B](a: A)(f: A => F[Either[A, B]]): F[B]

    def flatten[A](ffa: F[F[A]]): F[A] =
      flatMap(ffa)(identity)

    override def map[A, B](fa: F[A])(f: A => B): F[B] =
      flatMap(fa)(a => pure(f(a)))

    override def ap[A, B](ff: F[A => B])(fa: F[A]): F[B] =
      flatMap(ff)(f => map(fa)(f))
  }

  val optionMonad: Monad[Option] = new Monad[Option] {
    def pure[A](a: A): Option[A] = Some(a)

    def flatMap[A, B](fa: Option[A])(f: A => Option[B]): Option[B] = fa.flatMap(f)

    def tailRecM[A, B](a: A)(f: A => Option[Either[A, B]]): Option[B] = {
      @annotation.tailrec
      def loop(x: A): Option[B] = f(x) match {
        case None => None
        case Some(Left(n)) => loop(n)
        case Some(Right(b)) => Some(b)
      }

      loop(a)
    }
  }

  def run(): Unit = {
    println("== 0. Спрощені type class-и ==")
    println(optionMonad.map(Option(1))(_ + 1))
    println(optionMonad.product(Option(1), Option("a")))
    println(optionMonad.flatten(Option(Option(1))))
    println(optionMonad.void(Option(42)))
  }
}

object Contexts {

  import cats.Functor
  import cats.syntax.all.*

  type Result[A] = Either[String, A]

  def double[F[_] : Functor](fa: F[Int]): F[Int] =
    fa.map(_ * 2)

  def run(): Unit = {
    println("\n== 1. Контекст F[_] ==")
    println(double(Option(21)))
    println(double(List(1, 2)))
    println(double[Result](Right(5)))
  }
}

object FunctorExamples {

  import cats.Functor
  import cats.syntax.all.*

  def basics(): Unit = {
    println(Option(3).map(_ + 1))
    println(Option.empty[Int].map(_ + 1))
    println(List(1, 2, 3).map(_ * 10))
    println((Left("err"): Either[String, Int]).map(_ + 1))

    val inc: Int => Int = _ + 1
    val incOpt = Functor[Option].lift(inc)
    println(incOpt(Some(1)))
  }

  def derived(): Unit = {
    println(Functor[Option].as(Option(1), "x"))
    println(Functor[List].void(List(1, 2)))
    println(
      Functor[List].compose[Option]
        .map(List(Some(1), None))(_ + 1)
    )
  }

  sealed trait Tree[+A]

  case class Leaf[A](v: A) extends Tree[A]

  case class Node[A](l: Tree[A], r: Tree[A]) extends Tree[A]

  implicit val treeFunctor: Functor[Tree] =
    new Functor[Tree] {
      def map[A, B](t: Tree[A])(f: A => B): Tree[B] =
        t match {
          case Leaf(v) => Leaf(f(v))
          case Node(l, r) => Node(map(l)(f), map(r)(f))
        }
    }

  def identityLaw[F[_] : Functor, A](fa: F[A]): Boolean =
    Functor[F].map(fa)(identity) == fa

  def compositionLaw[F[_] : Functor, A, B, C](fa: F[A], f: A => B, g: B => C): Boolean =
    Functor[F].map(Functor[F].map(fa)(f))(g) == Functor[F].map(fa)(f andThen g)

  def badMap[A, B](xs: List[A])(f: A => B): List[B] = xs.reverse.map(f)

  case class User(id: Int, name: String)

  def fetchUser(id: Int): Future[User] = Future.successful(User(id, "Ann"))

  def libraries(): Unit = {
    val user: Future[User] = fetchUser(42)
    println(Await.result(user.map(_.name), 1.second))

    println(List(1, 2).fproduct(_ * 10))

  }

  def run(): Unit = {
    println("\n== 2. Functor ==")
    basics()
    derived()

    val t: Tree[Int] = Node(Leaf(1), Leaf(2))
    println(t.map(_ * 10))
    println(treeFunctor.as(t, "x"))

    println(s"identity law (Tree):    ${identityLaw(t)}")
    println(s"composition law (Tree): ${compositionLaw(t, (_: Int) + 1, (_: Int) * 2)}")
    println(s"identity law (Option):  ${identityLaw(Option(3))}")
    println(s"badMap порушує тотожність: ${badMap(List(1, 2))(identity)}")

    libraries()
  }
}

object ApplicativeExamples {

  import cats.Applicative
  import cats.data.ValidatedNec
  import cats.syntax.all.*

  def whyApplicative(): Unit = {
    val a = Option(2);
    val b = Option(3)
    val stuck: Option[Int => Int] = a.map(x => (y: Int) => x + y)
    println(stuck.ap(b))
    println((a, b).mapN(_ + _))
    println((a, Option.empty[Int]).mapN(_ + _))
  }

  def pureExamples(): Unit = {
    println(1.pure[Option])
    println(1.pure[List])
    println(Applicative[Option].product(Option(1), Option("a")))
  }

  def laws(): Unit = {
    val F = Applicative[Option]
    val fa = Option(5)
    val f: Int => Int = _ + 1
    val g: Int => Int = _ * 2
    val u: Option[Int => Int] = Some(f)
    val v: Option[Int => Int] = Some(g)

    val identityOk = F.ap(F.pure((x: Int) => x))(fa) == fa
    val homomorphism = F.ap(F.pure(f))(F.pure(5)) == F.pure(f(5))
    val interchange = F.ap(u)(F.pure(5)) == F.ap(F.pure((h: Int => Int) => h(5)))(u)
    val compose = (h1: Int => Int) => (h2: Int => Int) => h1 compose h2
    val composition = F.ap(F.ap(F.map(u)(compose))(v))(fa) == F.ap(u)(F.ap(v)(fa))

    println(s"identity: $identityOk, homomorphism: $homomorphism, " +
      s"interchange: $interchange, composition: $composition")
  }

  case class User(name: String, age: Int)

  def name(s: String): ValidatedNec[String, String] =
    if (s.nonEmpty) s.validNec
    else "порожнє ім’я".invalidNec

  def age(n: Int): ValidatedNec[String, Int] =
    if (n >= 18) n.validNec
    else "вік < 18".invalidNec

  def validated(): Unit = {
    println((name(""), age(15)).mapN(User.apply))
    println((name("Ann"), age(30)).mapN(User.apply))

    val e = for {
      n <- name("").toEither
      a <- age(15).toEither
    } yield User(n, a)
    println(e)
  }

  def traverseExamples(): Unit = {
    println(List("1").traverse(_.toIntOption))
    println(List("1", "x").traverse(_.toIntOption))
    println(Await.result(Future.sequence(List(Future(1), Future(2))), 1.second))

  }

  sealed trait V[+A]

  case class Ok[A](a: A) extends V[A]

  case class Err(es: List[String]) extends V[Nothing]

  implicit val vApp: Applicative[V] = new Applicative[V] {
    def pure[A](a: A): V[A] = Ok(a)

    def ap[A, B](ff: V[A => B])(fa: V[A]): V[B] =
      (ff, fa) match {
        case (Ok(f), Ok(a)) => Ok(f(a))
        case (Err(e1), Err(e2)) => Err(e1 ++ e2)
        case (e: Err, _) => e;
        case (_, e: Err) => e
      }
  }

  def err[A](msg: String): V[A] = Err(List(msg))

  def ok[A](a: A): V[A] = Ok(a)

  def customApplicative(): Unit = {
    println((err[String]("ім’я"), err[Int]("вік")).mapN(User.apply))
    println((err[String]("ім’я"), ok(30)).mapN(User.apply))
  }

  def run(): Unit = {
    println("\n== 3. Applicative ==")
    whyApplicative()
    pureExamples()
    laws()
    validated()
    traverseExamples()
    customApplicative()
  }
}

object MonadExamples {

  import cats.Monad
  import cats.syntax.all.*

  case class User(id: Int, name: String)

  case class Addr(cityId: Int)

  case class City(name: String)

  def findUser(id: Int): Option[User] =
    if (id > 0) Some(User(id, "Ann")) else None

  def address(u: User): Option[Addr] = Some(Addr(u.id * 10))

  def cityOf(a: Addr): Option[City] = Some(City("Київ"))

  def whyMonad(): Unit = {
    println(findUser(1).map(address))
    println(findUser(1).flatMap(address))
    println(findUser(-1).flatMap(address))
  }

  def flattenExample(): Unit =
    println(Option(Option(1)).flatten)

  def forComprehension(id: Int): Unit = {
    val viaFor = for {
      user <- findUser(id)
      addr <- address(user)
      city <- cityOf(addr)
    } yield city.name

    val chainOfMaps =
      findUser(id).flatMap(user =>
        address(user).flatMap(addr =>
          cityOf(addr).map(city => city.name)))

    println(s"$viaFor == $chainOfMaps: ${viaFor == chainOfMaps}")
  }

  sealed trait Maybe[+A] {
    def flatMap[B](f: A => Maybe[B]): Maybe[B] =
      this match {
        case Just(a) => f(a);
        case _ => Empty
      }

    def map[B](f: A => B): Maybe[B] =
      flatMap(a => Just(f(a)))
  }

  case class Just[A](a: A) extends Maybe[A]

  case object Empty extends Maybe[Nothing]

  def div(a: Int, b: Int): Maybe[Int] =
    if (b == 0) Empty else Just(a / b)

  implicit val maybeMonad: Monad[Maybe] = new Monad[Maybe] {
    def pure[A](a: A): Maybe[A] = Just(a)

    def flatMap[A, B](fa: Maybe[A])(f: A => Maybe[B]): Maybe[B] = fa.flatMap(f)

    def tailRecM[A, B](a: A)(f: A => Maybe[Either[A, B]]): Maybe[B] = {
      @annotation.tailrec
      def loop(x: A): Maybe[B] = f(x) match {
        case Empty => Empty
        case Just(Left(next)) => loop(next)
        case Just(Right(b)) => Just(b)
      }

      loop(a)
    }
  }

  def laws(): Unit = {
    val M = maybeMonad
    val f: Int => Maybe[Int] = x => div(100, x)
    val g: Int => Maybe[Int] = x => Just(x + 1)
    val m: Maybe[Int] = Just(5)

    val leftIdentity = M.pure(5).flatMap(f) == f(5)
    val rightIdentity = m.flatMap(x => M.pure(x)) == m
    val associativity = m.flatMap(f).flatMap(g) == m.flatMap(x => f(x).flatMap(g))
    println(s"left identity: $leftIdentity, right identity: $rightIdentity, " +
      s"associativity: $associativity")
  }

  case class Counted[A](a: A, calls: Int) {
    def flatMap[B](f: A => Counted[B]): Counted[B] = {
      val r = f(a);
      Counted(r.a, r.calls + calls + 1)
    }
  }

  def maybeExamples(): Unit = {
    println(for {x <- div(100, 5); y <- div(x, 2)} yield y)
    println(for {x <- div(100, 5); y <- div(x, 0)} yield y)


    println((div(10, 2): Maybe[Int], div(9, 3): Maybe[Int]).mapN(_ + _))
    println(List(1, 2, 5).traverse(x => div(10, x)))
    println(List(1, 0).traverse(x => div(10, x)))

    println(maybeMonad.tailRecM[Int, Int](0)(n => Just(if (n < 100000) Left(n + 1) else Right(n))))

    println(Counted(1, 0).flatMap(x => Counted(x, 0)))
  }

  case class State[S, A](run: S => (S, A)) {
    def flatMap[B](f: A => State[S, B]): State[S, B] =
      State { s => val (s1, a) = run(s); f(a).run(s1) }

    def map[B](f: A => B): State[S, B] =
      flatMap(a => State(s => (s, f(a))))
  }

  def stateExample(): Unit = {
    val next: State[Int, Int] = State(n => (n + 1, n))
    val ids = for {a <- next; b <- next; c <- next}
      yield List(a, b, c)
    println(ids.run(10))
  }


  def run(): Unit = {
    println("\n== 4. Monad ==")
    whyMonad()
    flattenExample()
    forComprehension(1)
    forComprehension(-1)
    laws()
    maybeExamples()
    stateExample()
  }
}

object ChoosingAbstraction {

  import ApplicativeExamples.{User, age as checkAge, name as checkName}
  import cats.syntax.all.*

  case class Order(id: Int, userId: Int)

  def lastOrder(userId: Int): Option[Order] = Some(Order(7, userId))

  def run(): Unit = {
    println("\n== 5. Вибір абстракції ==")
    println((checkName("Ann"), checkAge(17)).mapN(User.apply))

    println(for {
      user <- MonadExamples.findUser(1)
      order <- lastOrder(user.id)
    } yield order)

  }
}

object Main {
  def main(args: Array[String]): Unit = {
//    Simplified.run()
//    Contexts.run()
//    FunctorExamples.run()
//    ApplicativeExamples.run()
    MonadExamples.run()
//    ChoosingAbstraction.run()
  }
}