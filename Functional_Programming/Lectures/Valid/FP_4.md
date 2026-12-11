# ФП — лекція 4 — сирий текст слайдів

Автоматично витягнуто з `FP_4.pptx` · 2026-10-06

> Це **дослівний текст слайдів** для швидкого пошуку — не конспект. Формули й рисунки-картинки
> сюди не потрапили, за точним записом — у сам файл.

---

## Слайд 1 · Функційне програмування на Scala

- // Лекція 4 · Scala

## Слайд 2 · sbt: стандартний інструмент збірки Scala-проєктів

- sbt компілює, запускає й тестує код, завантажує бібліотеки
- build.sbt: опис проєкту: назва, версія Scala, залежності
- Консоль sbt виконує команди без перезапуску JVM
- Інкрементальна компіляція: перезбирає лише змінені файли
- build.sbt (мінімальний)
- name := "my-project"
- scalaVersion := "3.9.0"
- Основні команди
- sbt відкрити консоль
- compile скомпілювати код
- run запустити main
- test запустити тести
- console Scala REPL з кодом проєкту
- clean видалити зібрані файли

## Слайд 3 · Підключення ScalaTest: одна залежність у build.sbt

- ScalaTest: бібліотека тестів для Scala з кількома стилями, працює з sbt без налаштувань
- % Test: залежність потрапляє лише в тестову збірку
- Код лежить у src/main/scala, тести у src/test/scala
- Назва файлу: клас + Suite, напр. MathUtilsSuite
- build.sbt
- libraryDependencies +=
- "org.scalatest" %% "scalatest" % "3.2.20" % Test
- Структура проєкту
- my-project/
- ├─ build.sbt
- └─ src/
- ├─ main/scala/MathUtils.scala
- └─ test/scala/MathUtilsSuite.scala

## Слайд 4 · Перший тест: клас, що наслідує AnyFunSuite

- test("назва") { … }: один тестовий випадок
- assert(отримано == очікувано): тест падає, якщо значення різні, і показує обидва
- Чисті функції тестувати найпростіше: той самий вхід дає той самий результат
- src/main/scala/MathUtils.scala
- object MathUtils {
- def sum(xs: List[Int]) = xs.foldLeft(0)(_ + _)
- }
- src/test/scala/MathUtilsSuite.scala
- import org.scalatest.funsuite.AnyFunSuite
- class MathUtilsSuite extends AnyFunSuite {
- test("sum додає всі елементи") {
- assert(MathUtils.sum(List(1, 2, 3)) == 6)
- }
- test("sum порожнього списку = 0") {
- assert(MathUtils.sum(Nil) == 0)
- }
- }

## Слайд 5 · Основні перевірки: assert, assertResult, assertThrows


| Перевірка | Коли використовувати | Приклад |
|---|---|---|
| assert(a == b) | значення мають збігатися | assert(sum(Nil) == 0) |
| assertResult(b)(a) | очікуване йде першим | assertResult(0)(sum(Nil)) |
| assert(умова) | перевірити логічну умову | assert(xs.nonEmpty) |
| assertThrows[E](…) | код має кинути виняток E | assertThrows[ArithmeticException](1/0) |

## Слайд 6 · Запуск: sbt test показує, який тест упав і чому

- sbt test: запустити всі тести
- sbt "testOnly MathUtilsSuite": лише один клас
- sbt ~test: перезапуск після кожного збереження
- При падінні ScalaTest показує обидва значення і рядок у файлі тесту
- Вивід, якщо в sum помилково foldLeft(1)
- MathUtilsSuite:
- - sum додає всі елементи *** FAILED ***
- 7 did not equal 6 (MathUtilsSuite.scala:4)
- - sum порожнього списку = 0 *** FAILED ***
- 1 did not equal 0 (MathUtilsSuite.scala:7)
- Tests: succeeded 0, failed 2
- *** 2 TESTS FAILED ***

## Слайд 7 · Добрий тест: одна поведінка й зрозуміла назва

- Погано: усе в одному тесті
- // перша помилка зупиняє решту перевірок
- test("test1") {
- assert(sum(List(1, 2, 3)) == 6)
- assert(sum(Nil) == 0)
- assert(sum(List(-1, 1)) == 0)
- }
- Добре: по тесту на випадок
- // назва тесту описує поведінку
- test("sum додає всі елементи") {
- assert(sum(List(1, 2, 3)) == 6)
- }
- test("sum порожнього списку = 0") {
- assert(sum(Nil) == 0)
- }
- test("sum з від'ємними числами") {
- assert(sum(List(-1, 1)) == 0)
- }

## Слайд 8 · implicit: компілятор підставляє те, що не написано явно

- Implicit: значення або функція, яку компілятор підставляє сам
- Пошук запускається, коли бракує аргументу, не збігається тип або в типу немає методу
- Усе вирішується під час компіляції: помилку пошуку видно до запуску
- Scala 3 розділила implicit на given/using, Conversion і extension
- Scala 2: одне слово, чотири форми
- implicit val cfg: Config = ...
- def f(x: Int)(implicit c: Config)
- implicit def toB(a: A): B = ...
- implicit class Ops(a: A) { ... }
- Scala 3: окрема конструкція на кожну
- given Config = ...
- def f(x: Int)(using c: Config)
- given Conversion[A, B] = ...
- extension (a: A) def ...

## Слайд 9 · Implicit-параметри передають контекст без повторення в кожному виклику

- Окремий список (implicit ...) компілятор заповнює сам
- Кандидат: implicit-значення потрібного типу в області видимості
- Немає кандидата або їх два: помилка компіляції
- Явна передача завжди можлива, напр. ExecutionContext чи Ordering
- Scala 2
- case class Config(lang: String)
- def greet(name: String)
- (implicit cfg: Config): String =
- s"[${cfg.lang}] Hello, $name"
- implicit val cfg: Config = Config("uk")
- greet("Olena") // [uk] Hello...
- greet("Olena")(Config("en")) // явно
- Scala 3
- def greet(name: String)(using cfg: Config)
- given Config = Config("uk")

## Слайд 10 · Implicit займає окремий список параметрів, тому йде в парі з currying

- Синтаксис: implicit діє на весь список, тому контекст виносять в окремий, останній
- Виклик: явні аргументи пишуться як звичайно: f(x), а не f(x)(ctx)
- Типи: перший список фіксує A, і компілятор знає, що шукати Ordering[Int]
- DSL: тіло в одному списку, контекст в іншому, як у Future
- Контекст — окремий останній список
- def sort[A](xs: List[A])
- (implicit ord: Ordering[A]) =
- xs.sorted(ord)
- sort(List(3, 1, 2)) // Ordering[Int]
- sort(List(3, 1, 2))(Ordering[Int].reverse)
- Без окремого списку не можна
- def f(x: Int, implicit c: Ctx) // ✗
- DSL: тіло + неявний контекст
- def inTx[A](body: => A)(implicit db: Db): A
- inTx { save(user) } // db неявно
- Future { compute() } // ExecutionContext

## Слайд 11 · Компілятор шукає implicit спершу локально, потім у companion object

- Крок 1: локальні визначення, члени класу та імпорти
- Крок 2: companion object самого типу і його параметрів
- Кілька кандидатів: перемагає найспецифічніший, інакше помилка ambiguous implicit
- scalac -Xprint:typer показує, що саме підставив компілятор
- Локального немає: береться companion (крок 2)
- trait Show[A] { def show(a: A): String }
- object Show {
- implicit val intShow: Show[Int] =
- i => s"Int($i)"
- }
- def p[A](a: A)(implicit s: Show[A]) =
- s.show(a)
- p(1) // Int(1)
- Додали локальне: крок 1 має пріоритет
- implicit val hash: Show[Int] = i => s"#$i"
- p(1) // #1

## Слайд 12 · Implicit-перетворення змінюють тип автоматично

- Спрацьовує, коли тип виразу не відповідає очікуваному
- Або коли методу немає: 1 to 10 перетворює Int на RichInt
- Потрібен import scala.language.implicitConversions, інакше попередження
- Ризик: приховане перетворення важко помітити, тому краще extension або явний метод
- Scala 2: оголошення
- import scala.language.implicitConversions
- case class Meters(v: Double)
- implicit def intToMeters(i: Int): Meters =
- Meters(i.toDouble)
- Де спрацьовує (що підставляє компілятор)
- val d: Meters = 5 // intToMeters(5)
- def run(m: Meters) = ???
- run(10) // run(intToMeters(10))
- 1 to 10 // intWrapper(1).to(10)
- Scala 3
- given Conversion[Int, Meters] =
- i => Meters(i.toDouble)

## Слайд 13 · Implicit class додає методи до наявних типів

- Компілятор обгортає 4 у IntOps(4), бо в Int немає методу squared
- extends AnyVal прибирає створення обʼєкта в runtime
- Обмеження: один параметр конструктора, оголошення всередині object, class чи trait
- Так влаштовані .asScala для Java-колекцій і методи StringOps
- Scala 2
- object syntax {
- implicit class IntOps(val n: Int)
- extends AnyVal {
- def squared: Int = n * n
- def isEven: Boolean = n % 2 == 0
- }
- }
- import syntax._
- 4.squared // 16
- Scala 3
- extension (n: Int)
- def squared: Int = n * n

## Слайд 14 · Type class поєднує trait, implicit-екземпляри та implicit-параметр

- Trait описує поведінку, implicit-екземпляри реалізують її для конкретних типів
- Implicit def з implicit-параметром виводить Encoder[List[A]] з Encoder[A]
- Нові типи підтримуються без зміни коду бібліотеки
- Приклади: Ordering, Numeric, кодеки Circe
- Type class Encoder
- trait Encoder[A] { def encode(a: A): String }
- object Encoder {
- implicit val int: Encoder[Int] = _.toString
- implicit def list[A](implicit e: Encoder[A])
- : Encoder[List[A]] =
- _.map(e.encode).mkString("[", ",", "]")
- }
- Використання
- def toJson[A](a: A)(implicit e: Encoder[A]) =
- e.encode(a)
- toJson(List(1, 2)) // [1,2]
- // компілятор: toJson(...)(list(int))

## Слайд 15 · Context bound [A: Ordering] скорочує запис implicit-параметра

- [A: Ordering] означає: має існувати implicit Ordering[A]
- Параметр без імені дістають через implicitly[T], у Scala 3 через summon[T]
- Зручно, коли екземпляр лише передається далі
- Повна форма
- def max[A](xs: List[A])
- (implicit ord: Ordering[A]): A =
- xs.reduce(ord.max)
- Context bound
- def max[A: Ordering](xs: List[A]): A =
- xs.reduce(implicitly[Ordering[A]].max)
- max(List(3, 7, 2)) // 7
- Scala 3
- def max[A: Ordering](xs: List[A]): A =
- xs.reduce(summon[Ordering[A]].max)

## Слайд 16 · Scala 3 замінює implicit окремою конструкцією для кожної задачі


| Задача | Scala 2 | Scala 3 |
|---|---|---|
| Оголосити значення | implicit val x: T = ... | given T = ... |
| Параметр контексту | (implicit x: T) | (using x: T) |
| Отримати екземпляр | implicitly[T] | summon[T] |
| Перетворення типів | implicit def f(a: A): B | given Conversion[A, B] |
| Методи-розширення | implicit class Ops(a: A) | extension (a: A) |
| Імпорт implicit | import lib._ | import lib.given |

## Слайд 17 · Моноїд — тип з асоціативною операцією combine і нейтральним empty

- Моноїд: тип A, операція combine(x, y): A і значення empty
- Приклади: Int з + і 0, String з ++ і "", List з ++ і Nil
- Один тип, кілька моноїдів: Int з * і 1, Boolean з && і true
- Type class: інстанси передаються через implicit, як Encoder на слайді 13
- Інтерфейс
- trait Monoid[A] {
- def empty: A
- def combine(x: A, y: A): A
- }
- Інстанс для Int під додаванням
- implicit val intAdd: Monoid[Int] =
- new Monoid[Int] {
- def empty = 0
- def combine(x: Int, y: Int) = x + y
- }

## Слайд 18 · Моноїд має два закони: асоціативність і нейтральність empty

- Асоціативність: (x ⊕ y) ⊕ z == x ⊕ (y ⊕ z), де ⊕ — combine
- Нейтральність: empty ⊕ x == x і x ⊕ empty == x
- Комутативність не потрібна: "ab" ++ "c" ≠ "c" ++ "ab", але String — моноїд
- Не моноїди: віднімання і середнє, бо вони не асоціативні
- Закони як перевірка в ScalaTest
- def laws[A](x: A, y: A, z: A)
- (implicit m: Monoid[A]) = {
- import m._
- assert(combine(combine(x, y), z) ==
- combine(x, combine(y, z)))
- assert(combine(empty, x) == x)
- assert(combine(x, empty) == x)
- }
- test("Int під +") { laws(1, 2, 3) }
- Асоціативність дає паралельність
- (a ⊕ b) ⊕ (c ⊕ d) // дві половини окремо

## Слайд 19 · Один моноїд дає згортку для чисел, рядків, Option і Map

- combineAll: згортає будь-яку колекцію, порожня дає empty
- foldMap: спершу перетворює кожен елемент, потім згортає
- Option і Map: моноїд для A дає моноїд для Option[A] і Map[K, A]
- Паралельні обчислення: дані діляться на частини й зливаються (MapReduce, Spark)
- Згортка будь-якої колекції
- def combineAll[A](xs: List[A])
- (implicit m: Monoid[A]): A =
- xs.foldLeft(m.empty)(m.combine)
- combineAll(List(1, 2, 3)) // 6
- foldMap: сумарна довжина слів
- words.foldMap(_.length) // Cats
- Злиття Map у Cats (|+| = combine)
- Map("a" -> 1) |+| Map("a" -> 2, "b" -> 3)
- // Map(a -> 3, b -> 3)

