# ФП — лекція 5 — сирий текст слайдів

Автоматично витягнуто з `FP_5.pptx` · 2026-10-24

> Це **дослівний текст слайдів** для швидкого пошуку — не конспект. Формули й рисунки-картинки
> сюди не потрапили, за точним записом — у сам файл.

---

## Слайд 1 · Функційне програмування на Scala

- // Лекція 5 · Scala

## Слайд 2 · Кожна наступна абстракція додає одну операцію

- Кожна монада є аплікативом, кожен аплікатив є функтором
- Functor
- map
- Змінити значення всередині контексту
- fa.map(f)
- Applicative
- + pure, ap, mapN
- Поєднати незалежні контексти
- (fa, fb).mapN(f)
- Monad
- + flatMap
- Наступний крок залежить від попереднього
- fa.flatMap(a => g(a))

## Слайд 3 · F[_] описує контекст, у якому живе значення

- Option[A]: значення може бути відсутнім
- List[A]: нуль або більше значень
- Either[E, A]: результат або помилка типу E
- Future[A], IO[A]: значення з’явиться пізніше, після ефекту
- Конструктор типу F[_]
- Option[Int] // F = Option, A = Int
- type Result[A] = Either[String, A]
- Одна функція для всіх контекстів
- def double[F[_]: Functor](fa: F[Int]): F[Int] =
- fa.map(_ * 2)
- double(Option(21)) // Some(42)
- double(List(1, 2)) // List(2, 4)
- double[Result](Right(5)) // Right(10)

## Слайд 4 · Функтор

- // Частина 1 · map

## Слайд 5 · Функтор змінює значення, не виймаючи його з контексту

- Ідея: маємо F[A] і функцію A => B, отримуємо F[B]
- Форма незмінна: map не додає й не прибирає елементів
- Порожній контекст: None і Left проходять крізь map без змін
- Lift: функцію A => B можна підняти до F[A] => F[B]
- map для різних контекстів
- Option(3).map(_ + 1) // Some(4)
- Option.empty[Int].map(_ + 1) // None
- List(1, 2, 3).map(_ * 10) // List(10, 20, 30)
- Left("err").map(_ + 1) // Left(err)
- lift: функція над контекстом
- val inc: Int => Int = _ + 1
- val incOpt = Functor[Option].lift(inc)
- incOpt(Some(1)) // Some(2)

## Слайд 6 · Інтерфейс Functor складається з одного методу map

- map: єдиний абстрактний метод, решта виводиться з нього
- lift, as, void: похідні операції для кожного інстансу
- Type class: інстанс передається через implicit, синтаксис з cats.syntax
- compose: два функтори дають функтор для F[G[A]]
- Спрощене визначення з Cats
- trait Functor[F[_]] {
- def map[A, B](fa: F[A])(f: A => B): F[B]
- def lift[A, B](f: A => B): F[A] => F[B] =
- fa => map(fa)(f)
- def as[A, B](fa: F[A], b: B): F[B] =
- map(fa)(_ => b)
- def void[A](fa: F[A]): F[Unit] = as(fa, ())
- }
- Композиція функторів
- Functor[List].compose[Option]
- .map(List(Some(1), None))(_ + 1)
- // List(Some(2), None)

## Слайд 7 · Два закони гарантують, що map лише перетворює значення

- Перевірка законів у Cats (cats-laws + discipline)
- checkAll("Tree.FunctorLaws", FunctorTests[Tree].functor[Int, Int, String])
- Порушення: «map», що змінює порядок елементів
- def badMap[A, B](xs: List[A])(f: A => B): List[B] = xs.reverse.map(f)
- badMap(List(1, 2))(identity) // List(2, 1) ≠ List(1, 2): закон тотожності порушено

| Закон | Формула | Що гарантує |
|---|---|---|
| Тотожність | fa.map(identity) == fa | map(x => x) нічого не змінює |
| Композиція | fa.map(f).map(g) == fa.map(f andThen g) | два проходи зливаються в один |

## Слайд 8 · Функтори вже є в Scala, Cats, cats-effect, ZIO і fs2

- Scala stdlib: Option, List, Either, Try, Future мають map
- Cats: інстанси Functor для стандартних типів і cats.data
- cats-effect, ZIO: map перетворює результат ефекту, не запускаючи його
- fs2: Stream.map обробляє кожен елемент потоку
- Future: перетворити відповідь сервісу
- val user: Future[User] = fetchUser(42)
- user.map(_.name) // Future[String]
- cats-effect IO: опис ефекту, ще не запущено
- IO(StdIn.readLine()).map(_.trim.toUpperCase)
- fs2: map над потоком
- Stream(1, 2, 3).map(_ * 2).toList // List(2, 4, 6)
- Cats: синтаксис для будь-якого F
- List(1, 2).fproduct(_ * 10) // List((1,10), (2,20))

## Слайд 9 · Власний функтор: map для бінарного дерева

- Крок 1: описати ADT Tree з Leaf і Node
- Крок 2: map рекурсивно, форма дерева незмінна
- Крок 3: implicit-інстанс Functor[Tree]
- Результат: lift, as, void і .map працюють одразу
- sealed trait Tree[+A]
- case class Leaf[A](v: A) extends Tree[A]
- case class Node[A](l: Tree[A], r: Tree[A]) extends Tree[A]
- implicit val treeFunctor: Functor[Tree] =
- new Functor[Tree] {
- def map[A, B](t: Tree[A])(f: A => B): Tree[B] =
- t match {
- case Leaf(v) => Leaf(f(v))
- case Node(l, r) => Node(map(l)(f), map(r)(f))
- }
- }
- Використання
- val t: Tree[Int] = Node(Leaf(1), Leaf(2))
- t.map(_ * 10) // Node(Leaf(10), Leaf(20))

## Слайд 10 · Аплікативний функтор

- // Частина 2 · pure · ap · mapN

## Слайд 11 · Функтор не вміє поєднати два незалежні контексти

- Задача: скласти два значення Option[Int]
- Лише map: функція застрягає в контексті: Option[Int => Int]
- Аплікатив: додає pure і ap, щоб застосувати F[A => B] до F[A]
- mapN: поєднує до 22 значень однією функцією
- Лише map: функція застрягла в контексті
- val a = Option(2); val b = Option(3)
- a.map(x => (y: Int) => x + y) // F[Int => Int]
- ap: застосувати F[A => B] до F[A]
- a.map(x => (y: Int) => x + y).ap(b) // Some(5)
- mapN: той самий результат коротше
- (a, b).mapN(_ + _) // Some(5)
- (a, Option.empty[Int]).mapN(_ + _) // None

## Слайд 12 · Applicative додає до map дві операції: pure і ap

- pure: кладе значення в мінімальний контекст без ефекту
- ap: застосовує F[A => B] до F[A]
- product, map2: еквівалентні ap, з них виводиться mapN
- Ієрархія Cats: Functor → Apply (ap) → Applicative (pure)
- Спрощене визначення з Cats
- trait Applicative[F[_]] extends Functor[F] {
- def pure[A](a: A): F[A]
- def ap[A, B](ff: F[A => B])(fa: F[A]): F[B]
- def product[A, B](fa: F[A], fb: F[B]): F[(A, B)] =
- ap(map(fa)(a => (b: B) => (a, b)))(fb)
- def map[A, B](fa: F[A])(f: A => B): F[B] =
- ap(pure(f))(fa)
- }
- pure для різних контекстів
- 1.pure[Option] // Some(1)
- 1.pure[List] // List(1)

## Слайд 13 · Закони аплікатива: pure нейтральний, ap асоціативний

- Перевірка в Cats: усі закони аплікатива однією командою
- checkAll("Validation", ApplicativeTests[V].applicative[Int, Int, String])

| Закон | Формула | Що гарантує |
|---|---|---|
| Тотожність | pure(identity) ap v == v | pure не додає ефекту |
| Гомоморфізм | pure(f) ap pure(x) == pure(f(x)) | pure зберігає звичайний виклик функції |
| Обмін | u ap pure(y) == pure((f: A => B) => f(y)) ap u | порядок для чистого аргументу не важливий |
| Композиція | pure(compose) ap u ap v ap w == u ap (v ap w) | ap можна групувати як композицію |

## Слайд 14 · Validated збирає всі помилки, а Either зупиняється на першій

- Either: монада, після першої помилки решта кроків не виконується
- Validated: аплікатив, тому кожне поле перевіряється незалежно
- ValidatedNec: помилки накопичуються в NonEmptyChain
- Застосування: форми, конфігурації, вхідні дані API
- Перевірки полів не залежать одна від одної
- def name(s: String): ValidatedNec[String, String] =
- if (s.nonEmpty) s.validNec
- else "порожнє ім’я".invalidNec
- def age(n: Int): ValidatedNec[String, Int] =
- if (n >= 18) n.validNec
- else "вік < 18".invalidNec
- mapN поєднує результати
- (name(""), age(15)).mapN(User)
- // Invalid(Chain(порожнє ім’я, вік < 18))
- (name("Ann"), age(30)).mapN(User)
- // Valid(User(Ann, 30))

## Слайд 15 · Аплікативи в бібліотеках: traverse, parMapN, парсери CLI

- traverse: List[A] і A => F[B] дають F[List[B]]
- Future.sequence: той самий прийом у стандартній бібліотеці
- parMapN: незалежні IO виконуються паралельно
- decline: парсер аргументів командного рядка будується через mapN
- traverse: усі рядки мають бути числами
- List("1").traverse(_.toIntOption) // Some(List(1))
- List("1", "x").traverse(_.toIntOption) // None
- cats-effect: два запити паралельно
- (fetchUser(id), fetchOrders(id)).parMapN(Profile)
- decline: опції командного рядка
- val host = Opts.option[String]("host", "Хост")
- val port = Opts.option[Int]("port", "Порт")
- (host, port).mapN(Config) // Opts[Config]

## Слайд 16 · Власний аплікатив: валідація з накопиченням помилок

- Тип: Ok(a) або Err(список помилок)
- ap: два Err зливають списки помилок
- pure: Ok(a), помилок немає
- Без монади: flatMap мусив би зупинитись на першій помилці
- sealed trait V[+A]
- case class Ok[A](a: A) extends V[A]
- case class Err(es: List[String]) extends V[Nothing]
- implicit val vApp: Applicative[V] = new Applicative[V] {
- def pure[A](a: A): V[A] = Ok(a)
- def ap[A, B](ff: V[A => B])(fa: V[A]): V[B] =
- (ff, fa) match {
- case (Ok(f), Ok(a)) => Ok(f(a))
- case (Err(e1), Err(e2)) => Err(e1 ++ e2)
- case (e: Err, _) => e; case (_, e: Err) => e
- }
- }
- def err[A](msg: String): V[A] = Err(List(msg))
- (err[String]("ім’я"), err[Int]("вік")).mapN(User)
- // Err(List(ім’я, вік))

## Слайд 17 · Монада

- // Частина 3 · flatMap

## Слайд 18 · Монада дозволяє наступному кроку залежати від попереднього

- Задача: кожен крок повертає F[B] і потребує результату попереднього
- Лише map: отримуємо вкладений F[F[B]]
- flatMap: застосовує A => F[B] і сплющує результат
- Ланцюг: None або Left зупиняє всі наступні кроки
- Кожен крок може не вдатися
- def findUser(id: Int): Option[User] = ...
- def address(u: User): Option[Addr] = ...
- map дає вкладений контекст
- findUser(1).map(address) // Option[Option[Addr]]
- flatMap сплющує результат
- findUser(1).flatMap(address) // Some(Addr(...))
- findUser(-1).flatMap(address) // None

## Слайд 19 · Monad додає flatMap, і з нього виводяться map та ap

- flatMap: F[A] і A => F[B] дають F[B]
- flatten: F[F[A]] у F[A], еквівалент flatMap
- map і ap: виводяться з pure і flatMap
- tailRecM: у Cats гарантує рекурсію без переповнення стеку
- Спрощене визначення з Cats
- trait Monad[F[_]] extends Applicative[F] {
- def flatMap[A, B](fa: F[A])(f: A => F[B]): F[B]
- def tailRecM[A, B](a: A)(f: A => F[Either[A, B]]): F[B]
- def flatten[A](ffa: F[F[A]]): F[A] =
- flatMap(ffa)(identity)
- override def map[A, B](fa: F[A])(f: A => B): F[B] =
- flatMap(fa)(a => pure(f(a)))
- override def ap[A, B](ff: F[A => B])(fa: F[A]): F[B] =
- flatMap(ff)(f => map(fa)(f))
- }
- flatten
- Option(Option(1)).flatten // Some(1)

## Слайд 20 · Три закони монади дозволяють безпечно рефакторити ланцюги

- Перевірка в Cats
- checkAll("Maybe.MonadLaws", MonadTests[Maybe].monad[Int, Int, String])
- Порушення: flatMap рахує власні виклики, права тотожність не виконується
- case class Counted[A](a: A, calls: Int) { def flatMap[B](f: A => Counted[B]) =
- { val r = f(a); Counted(r.a, r.calls + calls + 1) } }
- Counted(1, 0).flatMap(x => Counted(x, 0)) // Counted(1, 1) ≠ Counted(1, 0)

| Закон | Формула | Що гарантує |
|---|---|---|
| Ліва тотожність | pure(a).flatMap(f) == f(a) | pure на вході нічого не додає |
| Права тотожність | m.flatMap(pure) == m | pure на виході нічого не додає |
| Асоціативність | m.flatMap(f).flatMap(g) == m.flatMap(a => f(a).flatMap(g)) | кроки можна групувати й виносити у функції |

## Слайд 21 · for-comprehension розгортається в ланцюг flatMap і map

- <-: кожен генератор, крім останнього, стає flatMap
- yield: останній генератор стає map
- if: умова в for стає withFilter
- Будь-який тип: достатньо методів flatMap і map
- Запис через for
- for {
- user <- findUser(id)
- addr <- address(user)
- city <- cityOf(addr)
- } yield city.name
- Що генерує компілятор
- findUser(id).flatMap(user =>
- address(user).flatMap(addr =>
- cityOf(addr).map(city => city.name)))

## Слайд 22 · Монади в бібліотеках описують ефекти, стан і залежності

- IO, ZIO: послідовні ефекти з обробкою помилок
- cats.data.State: обчислення зі станом без мутацій
- Reader, Kleisli: передача залежностей: конфіг, з’єднання
- doobie: ConnectionIO поєднує SQL-кроки в одну транзакцію
- cats-effect: програма як значення
- val program: IO[Unit] = for {
- _ <- IO.println("Ваше ім’я?")
- name <- IO.readLine
- _ <- IO.println(s"Привіт, $name")
- } yield ()
- doobie: кроки однієї транзакції
- val tx: ConnectionIO[Int] = for {
- id <- insertUser(u)
- _ <- insertAudit(id)
- } yield id
- tx.transact(xa) // IO[Int]

## Слайд 23 · Власна монада Maybe: порожнє значення зупиняє ланцюг

- Тип: Just(a) або Empty
- flatMap: для Empty функція не викликається
- map і flatMap: вмикають синтаксис for
- Інстанс Monad: дає traverse, mapN та інше з Cats
- sealed trait Maybe[+A] {
- def flatMap[B](f: A => Maybe[B]): Maybe[B] =
- this match { case Just(a) => f(a); case _ => Empty }
- def map[B](f: A => B): Maybe[B] =
- flatMap(a => Just(f(a)))
- }
- case class Just[A](a: A) extends Maybe[A]
- case object Empty extends Maybe[Nothing]
- Використання у for
- def div(a: Int, b: Int): Maybe[Int] =
- if (b == 0) Empty else Just(a / b)
- for { x <- div(100, 5); y <- div(x, 2) } yield y
- // Just(10); div(x, 0) дав би Empty

## Слайд 24 · Власна монада State: стан передається без мутацій

- Ідея: функція S => (S, A) замість змінної
- flatMap: передає новий стан у наступний крок
- Аналог у Cats: cats.data.State з тим самим API
- Застосування: лічильники, генератори, парсери
- case class State[S, A](run: S => (S, A)) {
- def flatMap[B](f: A => State[S, B]): State[S, B] =
- State { s => val (s1, a) = run(s); f(a).run(s1) }
- def map[B](f: A => B): State[S, B] =
- flatMap(a => State(s => (s, f(a))))
- }
- Лічильник для генерації id
- val next: State[Int, Int] = State(n => (n + 1, n))
- val ids = for { a <- next; b <- next; c <- next }
- yield List(a, b, c)
- ids.run(10) // (13, List(10, 11, 12))

## Слайд 25 · map, ap і flatMap відрізняються тим, що бачить функція


| Абстракція | Операція | Сигнатура | Вміє | Не вміє |
|---|---|---|---|---|
| Functor | map | F[A] => (A => B) => F[B] | перетворити значення | поєднати два F |
| Applicative | ap, mapN | F[A => B] => F[A] => F[B] | поєднати незалежні F, накопичити помилки | обрати крок за результатом |
| Monad | flatMap | F[A] => (A => F[B]) => F[B] | залежні кроки | накопичити всі помилки |

## Слайд 26 · Обирайте найслабшу абстракцію, якої достатньо для задачі

- Кроки незалежні: аплікатив, можна паралелити й збирати помилки
- Крок залежить від результату: монада, виконання послідовне
- Сигнатура: F[_]: Functor обіцяє більше, ніж F[_]: Monad
- Validated: не має Monad, бо flatMap зламав би накопичення
- Незалежні перевірки: аплікатив
- (checkName(n), checkAge(a)).mapN(User)
- Залежні кроки: монада
- for {
- user <- findUser(id)
- order <- lastOrder(user.id)
- } yield order
- Незалежні запити: паралельно
- (fetchA, fetchB).parMapN(_ + _)

## Слайд 27 · Підсумки

- Functor: map і два закони: тотожність, композиція
- Applicative: pure і ap для незалежних обчислень, чотири закони
- Monad: flatMap для залежних кроків, три закони
- Правило: беріть найслабшу абстракцію, якої достатньо
- Завдання для самоперевірки
- 1. Functor для Pair[A](a: A, b: A)
- 2. Перевірити закони функтора для Option
- 3. Applicative для ZipList
- (поелементне поєднання списків)
- 4. Monad[Maybe] з tailRecM
- 5. Переписати for зі слайда про
- for-comprehension через flatMap
- 6. Чому Validated не може бути монадою?

