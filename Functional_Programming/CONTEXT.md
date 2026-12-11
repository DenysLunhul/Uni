# Функційне програмування

Оновлено: 2026-11-28 · джерело: приклад екзаменаційного білета, `Lectures/Valid/FP_1 18.13.08.pptx`, `FP_2.pptx`, `FP_3.pptx`, умова лаби 3 з ВНС; курс на ВНС — https://vns.lpnu.ua/course/view.php?id=19680 · що зробити — [TODO.md](TODO.md)

## Загальне

- Стек курсу: **Java / C# → Scala → Clojure → Spark**
- Форма контролю: 5 лабораторних (45 балів) + екзамен (55) = 100
- Екзамен — приклад білета № 0: [Екзамен_білет_приклад.docx](Lectures/Valid/Екзамен_білет_приклад.docx), текст — [.md](Lectures/Valid/Екзамен_білет_приклад.md) (Денис завантажив 2026-11-28). 10 тестів «що виведе / яке твердження правильне»: val, lazy val і def; виклик за назвою; foldLeft/foldRight; лінеаризація трейтів; Functor/Applicative/Monad; Either у for; Future; варіантність; implicit; **Spark — jobs і stages** (RDD, reduceByKey, cache). Далі задачі: хвостова рекурсія (5 б), функції вищого порядку (5 б), міні-програма (20 б), три UML-діаграми до неї (5 б). Балів за тести в білеті не вказано — якщо разом 55, на 10 тестів лишається 20 (висновок, не факт).

## Програма курсу

1. Вступ до функційного програмування
2. Основні сутності функційного програмування
3. Елементи ФП на Java/C#
4. Scala та функційне програмування
5. Поєднання функційного та об'єктно-орієнтованого програмування
6. Spark

## Лабораторні

**Варіант 11** — з лаби 2 і надалі (сказано 2026-09-11). Лаба 1 зроблена за варіантом 18.

### Додаткові вимоги (озвучені 2026-09-09)

- У першій і другій лабі обов'язково одне завдання має бути через рекурсію.
- Якщо у завданні пише посортувати чи забрати дублікати — бібліотечну функцію,
  яка сортує чи забирає дублікати, використовувати не можна.

| # | Варіант | Папка | Тема | Бали |
|---|---|---|---|---|
| 1 | 18 | [`Labs/Lab_1/`](Labs/Lab_1/README.md) | паліндром + видалення пробілів, Java | 5 |
| 2 | 11 | [`Labs/Lab_2/`](Labs/Lab_2/README.md) | прості числа в списку + сума квадратів, Scala | 5 |
| 3 | 11 — туристична агенція | [`Labs/Lab_3/`](Labs/Lab_3/README.md) | монади (Option, Either, Future, власна), моноїди, implicit, for-comprehension, колекції; Scala | 10 |
| 4 | 11 — система онлайн-курсів | [`Labs/Lab_4/`](Labs/Lab_4/README.md) | ООП у Scala: класи (primary/secondary конструктори), case-класи, трейти, об'єкти + чисті функції, `map`/`flatMap`/`filter`/`fold`, `Option`/`Either`/`Try`; тести ScalaTest; **обов'язково лінеаризація трейтів, sealed, companion objects і нетривіальна задача** (викладач, 2026-11-02) | 10 |
| 5 | датасет на вибір (Kaggle): зарядка електромобілів у Пало-Альто | [`Labs/Lab_5/`](Labs/Lab_5/README.md) | Spark + Scala: локальний Spark-кластер, трансформації й звіти над датасетом, результат — файли; захист — показ кластера, коду, деплою й результату (умова з ВНС, 2026-11-20) | 15 |

Дедлайни й статуси — у [TODO.md](TODO.md).

## Лекції

Джерело правди — `Lectures/Valid/`. У `Lectures/Deprecated/` лежать FP_1…FP_9 — неактуальні, лежать на всякий випадок (FP_5 і FP_7 там — старі версії; актуальні — у `Valid/`; FP_6 і FP_8 у `Valid/` поки нема).

| # | Тема | Файл | Дослівний текст | Конспект |
|---|---|---|---|---|
| 1 | Вступ до функційного програмування | `Valid/FP_1 18.13.08.pptx`, 16 слайдів | [FP_1.md](Lectures/Valid/FP_1.md) | [Notes/FP_1.md](Notes/FP_1.md) — повний, під захист |
| 2 | Scala: синтаксис, def і val, списки, pattern matching, хвостова рекурсія, функції вищого порядку, композиція, каррування, call-by-value і call-by-name | `Valid/FP_2.pptx`, 21 слайд | [FP_2.md](Lectures/Valid/FP_2.md) | не робимо |
| 3 | Scala Worksheet і REPL, object, Tuple, методи колекцій (filter, map, flatMap, collect, reduce, fold, zip, withFilter), Option, Either, for-comprehension | `Valid/FP_3.pptx`, 20 слайдів | [FP_3.md](Lectures/Valid/FP_3.md) | — |
| 4 | sbt і тести ScalaTest, implicit (параметри, перетворення, implicit class), type class, context bound, Scala 3 `given`/`using`, моноїд (combine, empty, закони) | `Valid/FP_4.pptx`, 19 слайдів (Денис завантажив 2026-10-06) | [FP_4.md](Lectures/Valid/FP_4.md) | — |
| 5 | Functor (map, 2 закони), Applicative (pure, ap, mapN, Validated), Monad (flatMap, 3 закони), for-comprehension як flatMap/map, власні монади Maybe і State, вибір найслабшої абстракції | `Valid/FP_5.pptx`, 27 слайдів (Денис завантажив 2026-10-24); код лекції — `Valid/Monads.scala` | [FP_5.md](Lectures/Valid/FP_5.md) | — |
| 7 | ООП у Scala: клас, abstract class, ієрархія типів (Any, AnyVal, AnyRef, Null, Nothing), конструктори, case class, object і companion, trait і лінеаризація (stackable traits), sealed і повнота match, варіантність [+T], [-T], [T] | `Valid/FP_7.pptx`, 20 слайдів (Денис завантажив 2026-10-27) | [FP_7.md](Lectures/Valid/FP_7.md) | — |
| 9 | Apache Spark: історія (MapReduce → Spark), пам'ять замість диска, модулі (SQL, Streaming, MLlib, GraphX), ліниві трансформації й дії, Catalyst, driver / cluster manager / executors, application → job → stage → task, вузькі й широкі залежності, shuffle, broadcast, accumulator, RDD / DataFrame / Dataset, lineage, Row, cache і persist, coalesce і repartition, SparkSession | `Valid/FP_9.pptx`, 18 слайдів (Денис завантажив 2026-11-21; у `Deprecated/` — інша, стара версія FP_9) | [FP_9.md](Lectures/Valid/FP_9.md) | — |
| 10 | Apache Spark на практиці: формати (CSV, JSON, Avro, Parquet, ORC), статистика Parquet і predicate pushdown, partitionBy і partition pruning, Spark SQL і DataFrame → один план, explain, віконні функції, стратегії join, перекіс даних, AQE і salting, UDF проти вбудованих функцій, Spark UI, пам'ять executor і spark-submit, Structured Streaming, Delta Lake, інжест, Medallion, Lambda і Lakehouse, Airflow, менеджери кластерів (local, Standalone, YARN, Kubernetes), Spark на AWS і Databricks | `Valid/FP_10.pptx`, 26 слайдів (Денис завантажив 2026-11-21; на ВНС лекції нема) | [FP_10.md](Lectures/Valid/FP_10.md) | — |

## Нотатки

_Сюди пишемо все, що Денис розповідає по предмету._

- 2026-09-17 — конспекти лекцій не потрібні: Денис здав лаби 1–2 і сказав, що конспектів не треба.
- 2026-09-29 — чутка підтвердилась: лаба 3 — про монади й моноїди (Scala), умова — у [README лаби](Labs/Lab_3/README.md).
- 2026-11-02 — зведений конспект під лабу 4 (усе з лекцій 1–5 і 7: конструктори, case class, companion, трейти, лінеаризація, sealed, колекції, Option/Either/Try, тести + план варіанту 11) — [Notes/FP_Lab4.md](Notes/FP_Lab4.md).
