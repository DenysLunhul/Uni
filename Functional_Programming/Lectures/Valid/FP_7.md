# ФП — лекція 7 — сирий текст слайдів

Автоматично витягнуто з `FP_7.pptx` · 2026-10-27

> Це **дослівний текст слайдів** для швидкого пошуку — не конспект. Формули й рисунки-картинки
> сюди не потрапили, за точним записом — у сам файл.

---

## Слайд 1 · Функційне програмування на Scala

- // Лекція 7 · ООП у Scala

## Слайд 2 · Клас у Scala об'єднує дані, поведінку і наслідування

- Члени: поля val / var і методи def
- Доступ: усе публічне, якщо не private чи protected
- Наслідування: одне через extends, override для конкретних методів
- abstract class: має конструктор, але не має екземплярів
- Абстрактний клас і нащадок
- abstract class Animal(val name: String) {
- def sound: String // абстрактний
- def speak = s"$name: $sound"
- protected def kind = "тварина"
- }
- class Dog(name: String) extends Animal(name) {
- def sound = "Гав"
- private var tricks = 0 // лише в Dog
- override def toString = s"Dog($name)"
- }
- val d: Animal = new Dog("Рекс")
- d.speak // "Рекс: Гав"
- // d.kind // помилка: protected

## Слайд 3 · Усі типи Scala походять від Any, а Nothing лежить під усіма

- Any: корінь, дає ==, equals, toString
- AnyVal: значення без null, у JVM це примітиви
- AnyRef: усі класи, синонім java.lang.Object
- Null: тип null, підтип лише AnyRef
- Nothing: тип throw і ???, підтип усіх
- Any
- AnyVal
- AnyRef
- Int · Long · Double
- Char · Boolean · Unit
- String · List · Option
- ваші класи
- Null
- Nothing

## Слайд 4 · Первинний конструктор у Scala є тілом самого класу

- Заголовок класу: параметри в дужках і є конструктором
- Без val: параметр видно лише всередині класу
- val / var: параметр стає публічним полем
- Типові значення: замінюють перевантаження конструкторів
- Первинний конструктор
- class Account(
- val owner: String, // публічне, read-only
- var balance: Int = 0, // публічне, змінне
- limit: Int = 1000 // лише всередині
- ) {
- require(balance >= 0) // виконується при new
- println(s"Рахунок $owner")
- def canPay(sum: Int) = balance + limit >= sum
- }
- val a = new Account("Ira", balance = 50)
- a.owner // "Ira"
- // a.limit // помилка: не член класу

## Слайд 5 · Допоміжні конструктори завжди викликають первинний

- def this(...): оголошує допоміжний конструктор
- Перший рядок: обов'язковий виклик іншого конструктора this(...)
- private: class Token private (...) ховає конструктор від зовнішнього коду
- Scala 3: new можна не писати, компілятор додає apply
- Допоміжні та приватні конструктори
- class Temp(val celsius: Double) {
- // спершу виклик іншого this(...)
- def this(v: Double, unit: String) =
- this(if (unit == "F") (v - 32) / 1.8 else v)
- def this() = this(0.0)
- }
- new Temp(36.6)
- new Temp(98.6, "F") // celsius = 37.0
- Temp() // Scala 3: без new
- class Token private (val value: String)
- // new Token("x") // помилка: private

## Слайд 6 · Case class з одного рядка дає готовий незмінний тип даних

- Поля: усі параметри стають val, об'єкт незмінний
- Рівність: equals і hashCode порівнюють значення, а не посилання
- apply і unapply: створення без new і розбір у match
- copy: нова копія зі зміненими полями
- Що генерує компілятор
- case class Point(x: Int, y: Int)
- val p1 = Point(1, 2) // apply, без new
- val p2 = Point(1, 2)
- p1 == p2 // true: за значенням
- p1.toString // "Point(1,2)"
- val p3 = p1.copy(y = 10) // Point(1,10)
- // p1.x = 5 // помилка: x це val
- p3 match {
- case Point(0, _) => "на осі Y"
- case Point(x, y) => s"($x, $y)" // unapply
- }

## Слайд 7 · Object створює єдиний екземпляр замість static-членів

- Синглтон: один екземпляр на всю програму
- Лінива ініціалізація: тіло виконується при першому зверненні
- Замість static: утиліти, константи, точка входу main
- case object: синглтон із toString і підтримкою match
- Синглтон і точка входу
- object Config {
- println("ініціалізація") // лише один раз
- val maxConnections = 10
- def url(host: String) = s"$host:5432"
- }
- Config.maxConnections // друкує, потім 10
- Config.url("db") // без повторної ініц.
- object Main {
- def main(args: Array[String]): Unit =
- println("Старт")
- }
- // Scala 3: @main def run() = println("Старт")

## Слайд 8 · Companion object і його клас бачать private-члени один одного

- Умова: те саме ім'я і той самий файл
- Доступ з класу: через Email.salt або import Email.*
- Доступ з об'єкта: виклик private-конструктора класу
- Smart constructor: apply перевіряє дані і повертає Option
- Фабрика з перевіркою
- class Email private (val value: String) {
- def domain = value.split("@")(1)
- def hash = (Email.salt + value).hashCode
- }
- object Email {
- private val salt = "x9" // бачить клас
- def apply(s: String): Option[Email] =
- if (s.contains("@")) Some(new Email(s))
- else None // new доступний тут
- }
- Email("a@ua.com") // Some(Email)
- Email("oops") // None
- // new Email("x") // помилка поза companion

## Слайд 9 · Trait поєднує абстрактні методи, реалізацію і стан

- Абстрактне і конкретне: методи з тілом і без нього в одному трейті
- Стан: трейт може мати поля val і var
- Mixin: клас підключає кілька трейтів через with
- Scala 3: трейти приймають параметри, як класи
- Mixin кількох трейтів
- trait Greeter {
- def name: String // абстрактний
- def greet = s"Привіт, $name" // з реалізацією
- }
- trait Counter {
- private var n = 0 // стан у трейті
- def inc(): Int = { n += 1; n }
- }
- class Bot(val name: String)
- extends Greeter with Counter
- val b = new Bot("Scala")
- b.greet // "Привіт, Scala"
- b.inc() // 1

## Слайд 10 · Trait у Scala несе стан і порядок викликів, інтерфейс у Java лише контракт


| Аспект | Scala trait | Java interface |
|---|---|---|
| Стан | Поля val і var | Лише static final константи |
| Параметри | Scala 3: trait Named(name: String) | Конструкторів немає |
| Конфлікт методів | Розв'язує лінеаризація | Треба перевизначити: A.super.m() |
| super | Динамічний, залежить від порядку with | Статичний, лише прямий батько |
| Stackable | abstract override складає модифікатори | Аналога немає |
| Обмеження нащадків | trait може extends клас | Наслідує лише інтерфейси |

## Слайд 11 · Лінеаризація розгортає ромб трейтів в один ланцюжок викликів

- Ромб: A і B перевизначають hello
- trait Base {
- def hello = "Base"
- }
- trait A extends Base {
- override def hello = "A>" + super.hello
- }
- trait B extends Base {
- override def hello = "B>" + super.hello
- }
- class C extends A with B
- new C().hello // "B>A>Base"
- // super у B веде до A, а не до Base
- Порядок викликів super
- C
- B
- "B>" + super
- A
- "A>" + super
- Base
- "Base"
- AnyRef
- Any

## Слайд 12 · Компілятор будує лінеаризацію справа наліво

- Крок 1: випиши L(T) для кожного батька, починаючи з крайнього правого
- Крок 2: з'єднай списки і постав клас на початок
- Крок 3: з повторів залиш лише останнє входження
- Результат: кожен тип рівно один раз, Any завжди в кінці
- L(C) для class C extends A with B
- L(A) = A, Base, AnyRef, Any
- L(B) = B, Base, AnyRef, Any
- // C + L(B) + L(A):
- C, B, Base, AnyRef, Any,
- A, Base, AnyRef, Any
- // прибираємо ранні повтори:
- C, B, A, Base, AnyRef, Any
- // інший порядок with, інший ланцюжок:
- // D extends B with A
- D, A, B, Base, AnyRef, Any

## Слайд 13 · Порядок with змінює результат: stackable traits

- abstract override: трейт змінює метод, реалізація якого з'явиться пізніше
- Ланцюжок: виклик іде від крайнього правого трейту до класу
- Застосування: логування, валідація, кешування поверх одного інтерфейсу
- Модифікатори, що складаються
- trait Log { def log(m: String): String }
- class Plain extends Log {
- def log(m: String) = m
- }
- trait Upper extends Log {
- abstract override def log(m: String) =
- super.log(m.toUpperCase)
- }
- trait Stamp extends Log {
- abstract override def log(m: String) =
- super.log("ts:" + m)
- }
- (new Plain with Upper with Stamp).log("ok")
- // "TS:OK" Stamp → Upper → Plain
- (new Plain with Stamp with Upper).log("ok")
- // "ts:OK" Upper → Stamp → Plain

## Слайд 14 · Sealed закриває ієрархію: усі нащадки в одному файлі

- Обмеження: розширити sealed trait можна лише в його файлі
- Повний список: компілятор знає всі варіанти типу
- ADT: sealed trait і case class описують дані як суму варіантів
- Scala 3: enum є коротким записом того самого
- Алгебраїчний тип даних
- sealed trait Shape
- case class Circle(r: Double) extends Shape
- case class Rect(w: Double, h: Double)
- extends Shape
- case object Empty extends Shape
- // інший файл:
- // class Tri extends Shape // помилка
- // Scala 3, те саме через enum:
- enum Shape3 {
- case Circle(r: Double)
- case Rect(w: Double, h: Double)
- case Empty
- }

## Слайд 15 · Для sealed-типу компілятор перевіряє повноту match

- Повнота: пропущений варіант дає попередження під час компіляції
- Розбір: case class розкладається на поля через unapply
- Guard і @: умова if у case та прив'язка всього значення
- Новий варіант: компілятор вкаже кожен match, який треба оновити
- Pattern matching по ADT
- def area(s: Shape): Double = s match {
- case Circle(r) => math.Pi * r * r
- case Rect(w, h) if w == h => w * w // guard
- case Rect(w, h) => w * h
- case Empty => 0.0
- }
- def describe(s: Shape) = s match {
- case c @ Circle(r) if r > 10 => s"великий $c"
- case _: Rect => "прямокутник"
- }
- // warning: match may not be exhaustive.
- // It would fail on: Circle(_), Empty

## Слайд 16 · Коваріантність [+T] зберігає ієрархію: Box[Dog] є підтипом Box[Animal]

- Синтаксис: class Box[+T]
- Роль: продюсер, клас віддає значення T
- Де: контейнери, колекції, імутабельні структури
- Обмеження: T лише в output позиції; як аргумент методу він зламав би безпеку типів
- Box[Dog] можна передати як Box[Animal]
- open class Animal
- class Dog extends Animal
- // коваріантний контейнер
- case class Box[+T](value: T)
- val dogBox: Box[Dog] = Box(Dog())
- val animalBox: Box[Animal] = dogBox // ok
- // T в input позиції заборонено:
- // case class Box[+T](value: T):
- // def put(v: T): Box[T] // помилка
- // так само влаштовані List[+A], Option[+A]

## Слайд 17 · Контраваріантність [-T] розвертає ієрархію: обробник Animal підходить для Dog

- Синтаксис: class Serializer[-T]
- Логіка: хто обробляє будь-яку тварину, обробить і собаку
- Роль: споживач: серіалізатори, компаратори, обробники подій
- Обмеження: T лише в input позиції, як аргумент; повертати T не можна
- Споживач Animal замінює споживача Dog
- trait OutputChannel[-T] {
- def write(value: T): Unit // input позиція
- }
- val animalPrinter: OutputChannel[Animal] =
- new OutputChannel[Animal] {
- def write(value: Animal): Unit =
- println("Тварина")
- }
- // принтер для всіх тварин іде туди,
- // де очікують принтер для собак
- val dogPrinter: OutputChannel[Dog] = animalPrinter
- // def read(): T // помилка: output позиція

## Слайд 18 · Інваріантність [T] за замовчуванням: Box[Dog] і Box[Animal] не пов'язані

- Синтаксис: class Box[T], без + і -
- Зв'язок: жодного, хоч Dog і є підтипом Animal
- Роль: T і читають, і записують
- Де: мутабельні колекції: Array, ArrayBuffer, StringBuilder
- Чому Array[T] інваріантний
- class Cat extends Animal
- val dogs: Array[Dog] = Array(Dog())
- // val animals: Array[Animal] = dogs
- // помилка компіляції: Array інваріантний
- // якби Array був коваріантним:
- // animals(0) = Cat() // кіт серед собак
- // dogs(0).bark() // Runtime Error
- // у Java масиви коваріантні,
- // тому там це ArrayStoreException

## Слайд 19 · Знак біля T визначає роль типу: продюсер, споживач або обидва


| Варіантність | Знак | Зв'язок типів | Роль типу | Приклад |
|---|---|---|---|---|
| Коваріантність | [+T] | F[Dog] <: F[Animal] | Продюсер, видає T | List[+A], Option[+A] |
| Контраваріантність | [-T] | F[Animal] <: F[Dog] | Споживач, приймає T | Function1[-T, +R] |
| Інваріантність | [T] | Зв'язку немає | Читання і запис | Array[T], Buffer[T] |

## Слайд 20 · Підсумок


| Конструкція | Коли використовувати | Головна властивість |
|---|---|---|
| class | Об'єкт зі станом і поведінкою | Первинний конструктор є тілом класу |
| case class | Незмінні дані, повідомлення, DTO | equals, copy, unapply без коду |
| object | Утиліти, конфігурація, точка входу | Один лінивий екземпляр |
| companion object | Фабрики, smart constructors, given | Спільний доступ до private |
| trait | Спільна поведінка, mixin | Лінеаризація розв'язує конфлікти |
| sealed trait | Закритий набір варіантів (ADT) | Перевірка повноти match |

