# ФП · лаба 4 — усе, що треба знати (ООП у Scala)

Складено 2026-11-02 з лекцій 1–5 і 7 (`Lectures/Valid/`). Умова — [Labs/Lab_4/README.md](../Labs/Lab_4/README.md). Варіант 11 — система онлайн-курсів.
Вимоги викладача: **лінеаризація трейтів, sealed, companion objects, нетривіальна задача**, фокус як у лабі 5.

Читати по порядку. Розділи 1–6 — нове для лаби (лекція 7). Розділ 7 — те, що вже було в лабі 3 і тут просто використовується. Розділ 9 — як усе це зібрати в одну програму.

---

## 0. Що з чим пов'язано (карта)

| Вимога лаби | Конструкція Scala | Розділ |
|---|---|---|
| класи з primary і secondary конструкторами | `class`, `def this(...)` | 1 |
| case-класи для сутностей | `case class` | 2 |
| singleton для утиліт/глобальних даних | `object` | 3 |
| companion objects | `object` з тим самим іменем у тому самому файлі | 3 |
| трейти для базових елементів | `trait`, `with` | 4 |
| лінеаризація трейтів | порядок `with`, `super`, `abstract override` | 5 |
| sealed | `sealed trait`, `enum`, повний `match` | 6 |
| чисті методи, `map/flatMap/filter/fold` | колекції | 7 |
| `Option/Either/Try` | обробка відсутнього й помилок | 7 |
| іммутабельність | `val`, `copy`, нова колекція замість зміни | 7 |
| тести | ScalaTest `AnyFunSuite` | 8 |

---

## 1. Клас, конструктори, ієрархія типів (слайди 2–5)

**Клас** об'єднує дані (поля `val`/`var`) і поведінку (методи `def`). Усе публічне, якщо не `private`/`protected`.

**Наслідування:** лише одне, через `extends`. `override` обов'язковий для перевизначення конкретного методу.
**`abstract class`** — має конструктор, але екземплярів не має; може мати абстрактні методи (без тіла).

```scala
abstract class Animal(val name: String) {
  def sound: String                       // абстрактний
  def speak = s"$name: $sound"
  protected def kind = "тварина"          // видно тільки в класі й нащадках
}
class Dog(name: String) extends Animal(name) {
  def sound = "Гав"
  override def toString = s"Dog($name)"
}
val d: Animal = new Dog("Рекс")
d.speak            // "Рекс: Гав"
```

**Ієрархія типів** (слайд 3):
- `Any` — корінь, дає `==`, `equals`, `toString`.
- `AnyVal` — значення без `null` (на JVM — примітиви): `Int`, `Long`, `Double`, `Char`, `Boolean`, `Unit`.
- `AnyRef` — усі класи, синонім `java.lang.Object`: `String`, `List`, `Option`, ваші класи.
- `Null` — тип `null`, підтип лише `AnyRef`.
- `Nothing` — тип `throw` і `???`, підтип усіх типів.

**Первинний конструктор** — це заголовок класу з параметрами **і є тілом класу** (все тіло виконується при `new`):

```scala
class Account(
  val owner: String,          // публічне поле, лише читання
  var balance: Int = 0,       // публічне змінне поле, значення за замовчуванням
  limit: Int = 1000           // без val/var — видно лише всередині класу
) {
  require(balance >= 0)       // виконується при створенні; кидає виняток, якщо false
  def canPay(sum: Int) = balance + limit >= sum
}
val a = new Account("Ira", balance = 50)    // іменований аргумент
```

- Без `val`/`var` параметр — не поле (ззовні `a.limit` — помилка).
- **Значення за замовчуванням** замінюють перевантаження конструкторів.

**Допоміжний (secondary) конструктор** — `def this(...)`. **Перший рядок обов'язково викликає інший конструктор** `this(...)`:

```scala
class Temp(val celsius: Double) {
  def this(v: Double, unit: String) = this(if (unit == "F") (v - 32) / 1.8 else v)
  def this() = this(0.0)
}
new Temp(36.6);  new Temp(98.6, "F");  Temp()    // Scala 3: new можна не писати
```

**Приватний конструктор:** `class Token private (val value: String)` — ззовні `new Token("x")` не можна (див. companion, розділ 3).

---

## 2. Case class (слайд 6)

Одним рядком дає готовий **незмінний** тип даних. Компілятор генерує:

| Що | Навіщо |
|---|---|
| усі параметри — `val` | об'єкт незмінний |
| `equals`/`hashCode` за значенням | `Point(1,2) == Point(1,2)` → `true` (у звичайного класу — порівняння посилань) |
| `toString` | `Point(1,2)` |
| `apply` | створення без `new`: `Point(1, 2)` |
| `unapply` | розбір у `match`: `case Point(x, y) =>` |
| `copy` | нова копія зі зміненими полями: `p.copy(y = 10)` |

```scala
case class Point(x: Int, y: Int)
val p1 = Point(1, 2)
val p3 = p1.copy(y = 10)            // Point(1,10); p1 не змінився
p3 match {
  case Point(0, _) => "на осі Y"
  case Point(x, y) => s"($x, $y)"
}
```

**Для лаби:** сутності (`Course`, `Student`, `Teacher`, `Enrollment`, `Grade`) — case-класи. «Змінити» студента = `student.copy(...)`.
Case class може мати і тіло, і додаткові `def this`, і мати companion.

---

## 3. object і companion object (слайди 7–8; лекція 3, слайди 4–6)

**`object`** — клас, у якого **рівно один екземпляр** (Singleton вбудований у мову). У Scala **немає `static`** — замість нього `object`.
- Без `new`, звертаємось за іменем: `Config.maxConnections`.
- **Лінива ініціалізація:** тіло виконується один раз, при першому зверненні (не на старті програми). Потокобезпечно.
- Для чого: утиліти й константи, фабрики, точка входу (`main`), спільний стан/сервіс (логер, конфіг).
- **`case object`** — синглтон з `toString` і підтримкою `match` (варіант ADT без полів).

```scala
object Config {
  println("ініціалізація")              // лише раз, при першому зверненні
  val maxConnections = 10
  def url(host: String) = s"$host:5432"
}
// Scala 3 точка входу:  @main def run() = println("Старт")
```

**Companion object** — `object` з **тим самим іменем** що й клас і **в тому самому файлі**.
- Клас і companion **бачать `private`-члени один одного**.
- Типове застосування: **фабрика / smart constructor** — `apply` перевіряє дані й повертає `Option`/`Either`, а сам конструктор `private`.

```scala
class Email private (val value: String) {
  def domain = value.split("@")(1)
  def hash   = (Email.salt + value).hashCode        // клас бачить private companion
}
object Email {
  private val salt = "x9"
  def apply(s: String): Option[Email] =
    if (s.contains("@")) Some(new Email(s)) else None   // new доступний лише тут
}
Email("a@ua.com")   // Some(Email)
Email("oops")       // None
// new Email("x")   // помилка поза companion
```

Також у companion живуть `implicit`/`given` екземпляри (лекція 4, слайд 11: компілятор шукає implicit **спершу локально, потім у companion** типу) — приклад: `object Summary { implicit val summaryMonoid ... }` у лабі 3.

---

## 4. Trait (слайди 9–10)

**Trait** поєднує **абстрактні методи, реалізацію і стан** (поля `val`/`var`). Клас підключає кілька трейтів — **mixin** через `with`. Scala 3: трейти можуть мати параметри (`trait Named(name: String)`).

```scala
trait Greeter {
  def name: String                    // абстрактний
  def greet = s"Привіт, $name"        // з реалізацією
}
trait Counter {
  private var n = 0                   // стан у трейті
  def inc(): Int = { n += 1; n }
}
class Bot(val name: String) extends Greeter with Counter     // перший — extends, решта — with
```

Scala trait vs Java interface (слайд 10):

| | Scala trait | Java interface |
|---|---|---|
| Стан | поля `val`/`var` | лише константи |
| Конфлікт методів | розв'язує **лінеаризація** | треба `A.super.m()` вручну |
| `super` | **динамічний**, залежить від порядку `with` | статичний, прямий батько |
| Stackable | `abstract override` складає модифікатори | аналога немає |
| Може `extends` клас | так | ні |

---

## 5. Лінеаризація трейтів (слайди 11–13) — головна тема

**Проблема:** клас успадковує кілька трейтів, які перевизначають один метод (ромб). Яка версія виконається і що значить `super`?
**Відповідь:** компілятор розгортає всю ієрархію в **один ланцюжок** (лінеаризацію). `super` в трейті = **наступний у ланцюжку**, а не обов'язково прямий батько.

```scala
trait Base { def hello = "Base" }
trait A extends Base { override def hello = "A>" + super.hello }
trait B extends Base { override def hello = "B>" + super.hello }
class C extends A with B
new C().hello      // "B>A>Base"      super у B веде до A, а не до Base
```

**Алгоритм побудови L(T)** (справа наліво):
1. Випиши L(кожного батька), починаючи з **крайнього правого**.
2. З'єднай списки й **постав сам клас на початок**.
3. З повторів залиш **лише останнє входження**. `Any` завжди в кінці.

```
class C extends A with B
L(A) = A, Base, AnyRef, Any
L(B) = B, Base, AnyRef, Any
C + L(B) + L(A) = C, B, Base, AnyRef, Any, A, Base, AnyRef, Any
прибираємо ранні повтори  →  C, B, A, Base, AnyRef, Any
class D extends B with A  →  D, A, B, Base, AnyRef, Any      (інший порядок with → інший ланцюжок)
```

Виклик іде **зліва направо по ланцюжку** (C → B → A → Base): найправіший трейт у `with` виконується першим.

### Stackable traits — `abstract override`

Трейт змінює метод, **реалізація якого з'явиться пізніше** (її дасть клас/інший трейт). Тому `super` в ньому «абстрактний» → пишемо `abstract override`. Це дає **модифікатори, що складаються** (логування, валідація, кешування поверх одного інтерфейсу).

```scala
trait Log { def log(m: String): String }
class Plain extends Log { def log(m: String) = m }
trait Upper extends Log { abstract override def log(m: String) = super.log(m.toUpperCase) }
trait Stamp extends Log { abstract override def log(m: String) = super.log("ts:" + m) }

(new Plain with Upper with Stamp).log("ok")    // "TS:OK"   Stamp → Upper → Plain
(new Plain with Stamp with Upper).log("ok")    // "ts:OK"   Upper → Stamp → Plain
```

Розбір першого: Stamp додає `ts:` → `ts:ok`; Upper робить великими → `TS:OK`; Plain повертає. Другий: Upper → `OK`, Stamp → `ts:OK`.
**Порядок `with` змінює результат** — саме це треба показати в лабі й уміти пояснити.

Шпаргалка питань на захист: *«У якому порядку виконаються?»* → побудувати L(T) справа наліво; *«Що таке super в трейті?»* → наступний у лінеаризації; *«Навіщо abstract override?»* → трейт викликає `super`, реалізації якого ще нема.

---

## 6. Sealed, ADT, pattern matching (слайди 14–15; лекція 2, слайди 8–9; лекція 3, слайд 8)

**`sealed trait`/`sealed class`** — розширити можна **лише в тому самому файлі**. Компілятор знає **повний список варіантів**.
**ADT (алгебраїчний тип даних)** = `sealed trait` + `case class`/`case object` нащадки: тип описаний як **сума варіантів**.
Scala 3: `enum` — короткий запис того самого.

```scala
sealed trait Shape
case class Circle(r: Double) extends Shape
case class Rect(w: Double, h: Double) extends Shape
case object Empty extends Shape

enum Shape3 { case Circle(r: Double); case Rect(w: Double, h: Double); case Empty }
```

**Перевірка повноти `match`:** якщо пропустити варіант — **попередження при компіляції** (`match may not be exhaustive`). Додали новий варіант → компілятор вкаже **кожен `match`**, який треба оновити.

```scala
def area(s: Shape): Double = s match {
  case Circle(r)               => math.Pi * r * r
  case Rect(w, h) if w == h    => w * w          // guard: умова if
  case Rect(w, h)              => w * h
  case Empty                   => 0.0
}
def describe(s: Shape) = s match {
  case c @ Circle(r) if r > 10 => s"великий $c"  // @ — прив'язка всього значення
  case _: Rect                 => "прямокутник"   // перевірка типу
}
```

Інше про `match` з лекцій: розбір кортежів `case (n, 0) =>`, розпакування `val (lo, hi) = (1, 9)`, списків `case h :: t`, `case Nil`, `case x :: Nil`, `case List(1, _*)`.

### Варіантність (слайди 16–19) — теорія, в коді лаби не обов'язкова

| | Знак | Зв'язок | Роль | Приклад |
|---|---|---|---|---|
| Коваріантність | `[+T]` | `F[Dog] <: F[Animal]` | **продюсер**, віддає T (лише output) | `List[+A]`, `Option[+A]` |
| Контраваріантність | `[-T]` | `F[Animal] <: F[Dog]` | **споживач**, приймає T (лише input) | `Function1[-T, +R]` |
| Інваріантність | `[T]` | зв'язку нема | і читання, і запис | `Array[T]`, `ArrayBuffer` |

`Array` інваріантний, бо інакше `animals(0) = Cat()` поклав би кота в масив собак → помилка в runtime (у Java це `ArrayStoreException`).

---

## 7. Функційна частина (лекції 1–3, 5)

### Принципи (лекція 1)
- **Імутабельність:** об'єкт не змінюється, «зміна» = нова копія (`copy`, `xs :+ x`, `map`). Наслідки: нема гонок даних, локальне міркування, безпечне кешування.
- **Чиста функція:** (1) **детермінована** — ті самі аргументи → той самий результат; (2) **без побічних ефектів** — не пише у файл/БД/консоль, не змінює глобальне, не викликає `Random`/`now()`. **Referential transparency:** виклик можна замінити його результатом.
- **Рекурсія:** база + крок. **Хвостова** — рекурсивний виклик остання дія; акумулятор у параметрах; компілятор перетворює на цикл; `@tailrec` — перевірка (на не-хвостовій компіляція впаде).
- Лаба: чисті методи **повертають новий стан**, а не міняють старий; вивід (`println`) — лише в `main`.

### val / def / lazy val (лекція 2)
`val` — обчислюється раз при ініціалізації; `def` — на кожен виклик; `lazy val` — при першому доступі. `if`, `match`, блок `{}` — **вирази** (повертають значення). `s"x = $x"` — інтерполяція рядків.

### Функції — значення (лекція 2)
Лямбда `x => x + 1`, `_ * 2`; тип `Int => Int`; функція вищого порядку приймає/повертає функцію; `andThen` (зліва направо) / `compose` (справа наліво); каррування `add.curried`, `f(a)(b)`; call-by-value (за замовчуванням) vs call-by-name `x: => T` (обчислюється при кожному використанні; для логування, `retry`).

### Колекції (лекція 3) — `List` незмінний, усе повертає нову
| Метод | Що робить |
|---|---|
| `map(f)` | перетворює кожен елемент, розмір той самий |
| `filter(p)` / `filterNot(p)` | лишає / відкидає за умовою |
| `flatMap(f)` | `f` повертає колекцію, результати склеюються; з `Option` відкидає `None` |
| `collect { case ... }` | `filter + map` за один прохід по частковій функції |
| `foldLeft(z)(op)` | згортка з початковим значенням; тип результату може відрізнятись від типу елементів; порожня → `z` |
| `reduce(op)` | згортка без початкового; порожня → виняток (`reduceOption` безпечний) |
| `fold`, `foldRight` | `foldRight`: `op(елемент, акумулятор)` |
| `zip`, `zipWithIndex`, `unzip` | пари з однаковим індексом |
| `groupBy(f)` | `Map[ключ, List[...]]` |
| `find`, `headOption`, `exists`, `sortBy`, `sum`, `size` | пошук, перевірки, сортування |
| `withFilter` | ліниве фільтрування (використовується в `for` з `if`) |

`Tuple` — набір різних типів: `(a, b)`, `_1`, `val (x, y) = pair`; для моделей краще case class (поля з іменами).

### Option / Either / Try (лекція 3, слайди 16–17)
- **`Option[A]`** = `Some(x)` | `None` — замість `null`. `map`/`flatMap` чіпають лише `Some`. `getOrElse(default)`, `match`. `Map.get`, `find`, `headOption` повертають `Option`.
- **`Either[L, R]`** = `Right(x)` успіх | `Left(e)` помилка (з причиною). Правозміщений: `map`/`flatMap` працюють з `Right`, `Left` проходить без змін → **ланцюжок зупиняється на першій помилці**. `opt.toRight(err)` — `Option` → `Either`. `Either.cond(умова, право, ліво)`.
- **`Try[A]`** = `Success` | `Failure(виняток)` — для коду, що може кинути виняток (`Try(s.toInt)`). Є в умові лаби; `toEither`, `toOption`, `getOrElse`, `map`/`flatMap`. _(У лекціях не розбирається, лише згадано на слайді 14 лекції 1.)_
- Типова помилка в моделі — `sealed trait` з `case class` помилок (як `BookingError` у лабі 3): `Either[EnrollError, Enrollment]`.

### for-comprehension (лекція 3, слайди 18–20; лекція 5, слайд 21)
Синтаксичний цукор: компілятор переписує у `flatMap`/`map`/`withFilter`. Працює з будь-яким типом, у якого є `map` і `flatMap` (`Option`, `Either`, `List`, свої).

```scala
for { a <- parse("4"); b <- parse("5") } yield a + b       // Some(9); None, якщо хоч один None
// = parse("4").flatMap(a => parse("5").map(b => a + b))
```
Генератор `x <- xs` → `flatMap` (останній — `map`); `if` → `withFilter`; `s = ...` — проміжне значення; без `yield` → `foreach` (повертає `Unit`). У кроках одного `for` — один тип контейнера.

### Монада, функтор, моноїд — з лаби 3 (лекції 4–5)
- **Функтор:** `map` у контексті `F[_]`; закони: `map(id) = id`, `map(f).map(g) = map(f andThen g)`.
- **Монада:** додає `flatMap` (наступний крок залежить від попереднього) + `pure`; три закони (ліва/права одиниця, асоціативність). Свої: `Maybe`, `State`, `Logged` (лаба 3).
- **Моноїд:** `combine` асоціативна + нейтральний `empty`; `combineAll`/`foldMap` згортають колекцію.
- **implicit / given:** компілятор підставляє значення; пошук — спершу локально, потім у companion; Scala 2 `implicit` ↔ Scala 3 `given`/`using`/`extension`; `implicit class` додає методи до наявних типів; type class = trait + implicit-екземпляри; context bound `[A: Ordering]`.

У лабі 4 це **не обов'язково**, але (якщо хочеться) моноїд для підсумку успішності й `Either` для валідації вписуються природно.

---

## 8. Тести (лекція 4)

**sbt:** `sbt compile / run / test / console / clean`; код у `src/main/scala`, тести в `src/test/scala`; залежність `"org.scalatest" %% "scalatest" % "3.2.20" % Test` (вже в `build.sbt`).

```scala
import org.scalatest.funsuite.AnyFunSuite
class CourseSuite extends AnyFunSuite {
  test("студент з оцінкою ≥ 60 складає курс") { assert(Grading.passed(75)) }
  test("порожня оцінка → None") { assert(Grading.find(Nil, 1).isEmpty) }
  test("запис на повний курс — помилка") { assertResult(Left(CourseFull))(enroll(full, student)) }
  test("ділення на нуль") { assertThrows[ArithmeticException](1 / 0) }
}
```
Перевірки: `assert(a == b)`, `assertResult(очікуване)(отримане)`, `assert(умова)`, `assertThrows[E](...)`. **Один тест — одна поведінка, назва описує поведінку.** Запуск: `sbt test`, один клас: `sbt "testOnly CourseSuite"`.

---

## 9. Як зібрати лабу (план для варіанту 11)

Нетривіальна задача: **облік успішності з конвеєром обчислення підсумкової оцінки**, де лінеаризація реально впливає на результат.

| Частина | Реалізація | Що з вимог закриває |
|---|---|---|
| Сутності | `case class Course`, `Teacher`, `Student`, `Enrollment` | case-класи, іммутабельність |
| Базові елементи | `trait Identifiable { val id: Int }`, `trait Named` | трейти |
| Ієрархія результатів | `sealed trait EnrollmentStatus` (`Active`, `Completed(grade)`, `Dropped`), `sealed trait EnrollError` | **sealed**, повний `match` |
| Ієрархія оцінювання | `sealed trait Assessment` (`Exam`, `Homework`, `Project`) | sealed, `match` з guard |
| Конвеєр оцінки | `trait GradeCalc { def finalGrade(raw: Double): Double }`, клас `BaseGrade`; stackable: `Curve` (+бал), `LatePenalty` (−%), `Cap100` (≤ 100), `Rounding` | **лінеаризація**, `abstract override` |
| Приклад впливу порядку | `new BaseGrade with Cap100 with Curve` ≠ `new BaseGrade with Curve with Cap100` | вміти пояснити L(T) |
| Конструктори | `class Gradebook(val enrollments: List[Enrollment])` з primary і `def this()` (порожній журнал) | primary + secondary |
| Companion | `object Student` з `apply` (перевірка імені/групи → `Option`/`Either`), `private` конструктор; `object Gradebook` з фабриками | **companion objects** |
| Singleton | `object CourseCatalog` / `object GradeScale` (шкала 50/70/88) | `object` |
| Операції | `enroll`, `drop`, `recordGrade`, `average`, `topStudents`, `report` — усі чисті, повертають нові `Gradebook`/`Either` | `map/flatMap/filter/fold`, `Option/Either` |
| Тести | на кожну операцію, на порядок `with`, на `Left`/`None` | ScalaTest |

Рекомендований порядок роботи (≈ один підхід):
1. Розділи 1–6 цього файлу (особливо 5) — теорія, 30–40 хв.
2. Сутності + sealed-типи + companion → компілюється.
3. Конвеєр трейтів + тест на порядок `with`.
4. Операції з `Either`/`Option` і `fold`.
5. `main` з демонстрацією, тести, `sbt test`.
6. Записати рішення в `README.md` лаби (обґрунтування, що показує кожна вимога).

Правила репо для коду: **без коментарів**, bare minimum, простим кодом, `println` у `main`, без рандомайзера, усе всередині `Lab_4/`.
