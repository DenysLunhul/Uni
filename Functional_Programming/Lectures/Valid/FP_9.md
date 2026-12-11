# ФП — лекція 9 — сирий текст слайдів

Автоматично витягнуто з `FP_9.pptx` · 2026-11-21

> Це **дослівний текст слайдів** для швидкого пошуку — не конспект. Формули й рисунки-картинки
> сюди не потрапили, за точним записом — у сам файл.

---

## Слайд 1 · Apache Spark на Scala

- // Лекція 9 · Архітектура, кластер, RDD і DataFrame

## Слайд 2 · Spark створили у 2009 для швидких ітерацій замість MapReduce

- // До Spark
- // Епоха Spark
- 2004
- Google публікує модель MapReduce
- 2006
- Hadoop: відкриті MapReduce і HDFS
- 2009
- Spark стартує в AMPLab, UC Berkeley
- 2014
- Apache top-level, Spark 1.0
- 2016
- Spark 2.0: SparkSession і Dataset
- 2020
- Spark 3.0: адаптивне виконання (AQE)
- 2025
- Spark 4.0: Spark Connect, ANSI SQL
- Чому MapReduce повільний: кожен крок пише результат у HDFS, тому ітеративні алгоритми (ML, графи) та інтерактивні запити чекають на диск. Spark тримає проміжні дані в пам'яті.

## Слайд 3 · MapReduce пише проміжні дані на диск, Spark тримає їх у пам'яті

- Hadoop MapReduce
- Apache Spark
- HDFS
- map
- Диск
- reduce
- Диск
- map
- HDFS
- Кожен крок читає дані з диска й пише результат назад: ітерація = кілька повних проходів по I/O
- RAM
- HDFS
- map
- filter
- reduce
- HDFS
- Проміжні результати лишаються в пам'яті executors; диск потрібен лише для входу, результату й shuffle

## Слайд 4 · Одне ядро Spark обслуговує SQL, стримінг, ML і графи

- Spark SQL
- DataFrame, SQL-запити
- Streaming
- потоки як таблиці
- MLlib
- машинне навчання
- GraphX
- графові алгоритми
- Spark Core
- RDD, планувальник DAG, керування пам'яттю, відмовостійкість
- Менеджери кластера
- Standalone
- YARN
- Kubernetes
- local[*]
- Джерела даних
- HDFS
- S3
- Kafka
- Parquet
- JDBC
- API: Scala (мова, якою написано Spark), Java, Python, R і SQL працюють поверх одного ядра

## Слайд 5 · Трансформації будують план, а виконання запускає дія

- // Лінивий етап
- // Запуск дією
- Код
- трансформації
- Логічний план
- дерево операцій
- Оптимізатор
- Catalyst
- Фізичний план
- stages і tasks
- Виконання
- дія запускає job
- val words = spark.read.textFile("log.txt")
- .filter(_.contains("ERROR"))
- .map(_.split(" ")(0))
- // ще нічого не виконано
- words.count() // дія → job
- Трансформації лише додають вузли в DAG
- Catalyst переставляє фільтри та об'єднує кроки до запуску
- Дія (count, collect, write) запускає обчислення на кластері

## Слайд 6 · Driver планує, cluster manager дає ресурси, executors рахують

- Driver
- // керує застосунком
- main()
- ваша програма
- SparkSession
- точка входу
- DAG scheduler
- ділить job на stages
- Task scheduler
- роздає tasks executors
- Cluster Manager
- Spark Master, YARN або K8s
- Worker node 1
- Executor
- task task
- cache
- Executor
- task task
- cache
- Worker node 2
- Executor
- task task
- cache
- Executor
- task task
- cache
- 1
- 2
- 3
- 3
- tasks, broadcast →
- ← статуси, результати
- 1 Driver просить ресурси 2 master запускає executors на кожному worker 3 driver і executors спілкуються напряму

## Слайд 7 · Дія створює job, shuffle ділить його на stages, stage на tasks

- Application
- ваша програма з однією SparkSession
- Job
- запускається кожною дією
- Stage
- ділиться на межах shuffle
- Task
- одна партиція, один потік на executor
- Приклад: text.flatMap(_.split(" ")).map((_, 1)).reduceByKey(_ + _).collect()
- Stage 0 · flatMap → map
- task 0
- task 1
- task 2
- task 3
- 4 партиції → 4 tasks паралельно
- shuffle
- Stage 1 · reduceByKey
- task 0
- task 1
- 2 партиції після shuffle

## Слайд 8 · Дані між вузлами рухаються через shuffle, broadcast і collect

- Вузька залежність · map, filter
- P0
- P0
- P1
- P1
- P2
- P2
- Кожна партиція бере дані з однієї: без мережі
- Широка залежність · groupBy, join
- P0
- P0
- P1
- P1
- P2
- P2
- Кожна нова партиція збирає дані з усіх: shuffle
- Shuffle
- executors пишуть блоки на диск, інші читають їх мережею; найдорожча операція
- Broadcast
- driver один раз розсилає малу таблицю кожному executor (broadcast join)
- Accumulator
- executors лише додають значення, driver читає підсумок (лічильники)
- collect / take
- результат іде на driver; collect великих даних переповнює його пам'ять

## Слайд 9 · Spark закриває п'ять класів задач одним рушієм

- ETL-конвеєри
- Збір, очищення та об'єднання сирих даних у сховище
- логи → Parquet
- SQL-аналітика
- Запити й агрегації над терабайтами таблиць
- звіти, дашборди
- Стримінг
- Обробка подій з Kafka майже в реальному часі
- фрод, моніторинг
- ML-моделі
- Підготовка ознак і навчання моделей на всіх даних
- рекомендації
- Графи
- Аналіз зв'язків між користувачами й об'єктами
- PageRank, соцмережі

## Слайд 10 · Техногіганти запускають Spark на тисячах вузлів і петабайтах даних


| Компанія | Як використовує Spark | Масштаб |
|---|---|---|
| Meta | Конвеєр ранжування сутностей, перенесений з Hive на Spark | 90+ ТБ shuffle, 250 000 tasks в одному job; у 4,5–6 разів менше CPU1 |
| Netflix | ETL і рекомендації на Spark поверх YARN | 3 000 вузлів EC2 у двох кластерах2 |
| Apple, Uber | Виявлення шахрайства, персоналізація в реальному часі | Петабайти даних3 |
| OpenAI | Обробка та підготовка даних на великих кластерах | Петабайти даних4 |

## Слайд 11 · RDD, DataFrame і Dataset: три рівні абстракції над даними


| Критерій | RDD | DataFrame | Dataset[T] |
|---|---|---|---|
| Що це | Розподілена колекція об'єктів | Таблиця з іменованими колонками | Типізована таблиця об'єктів T |
| Схема | Немає | Є, перевіряється в runtime | Є, перевіряється компілятором |
| Оптимізація | Ні, виконує код як є | Catalyst + Tungsten | Catalyst + Tungsten |
| Безпека типів | Так (типи Scala) | Ні: Row, помилки в runtime | Так: помилки на компіляції |
| Мови | Scala, Java, Python | Scala, Java, Python, R, SQL | Лише Scala і Java |
| Коли брати | Низькорівневий контроль, неструктуровані дані | Більшість задач: SQL, ETL, аналітика | Складна бізнес-логіка з case class |

## Слайд 12 · RDD: незмінна розподілена колекція, що відновлюється за lineage

- R
- Resilient
- Відновлюється після збою: Spark перераховує втрачену партицію за lineage
- D
- Distributed
- Поділена на партиції, що лежать на різних executors
- D
- Dataset
- Незмінна колекція об'єктів: кожна трансформація дає нове RDD
- val sc = spark.sparkContext
- val nums = sc.parallelize(1 to 1000000, 8)
- val evens = nums.filter(_ % 2 == 0)
- val sq = evens.map(n => n.toLong * n)
- sq.reduce(_ + _) // дія
- // lineage: parallelize → filter → map
- println(sq.toDebugString)
- 8 — кількість партицій. Втрачену партицію Spark відновлює ланцюжком filter → map, без копій даних.

## Слайд 13 · DataFrame оптимізує Catalyst, Dataset додає перевірку типів

- DataFrame колонки за іменем
- Dataset[User] типізовані об'єкти
- val df = spark.read.json("users.json")
- df.filter($"age" > 18)
- .groupBy("city")
- .agg(avg("salary"))
- .show()
- // $"agee" → помилка лише в runtime
- case class User(name: String,
- age: Int, city: String)
- import spark.implicits._
- val ds = df.as[User]
- ds.filter(_.age > 18).map(_.name)
- // _.agee → помилка компіляції
- Row — один рядок DataFrame: нетипізований набір значень зі схемою (StructType). Поля читають за позицією або ім'ям, а типи перевіряються лише під час виконання.
- val r: Row = df.first(); r.getString(0); r.getAs[Int]("age")
- DataFrame = Dataset[Row]. Обидва проходять через Catalyst; .as[T] перетворює DataFrame на Dataset, .toDF() повертає назад.

## Слайд 14 · Широкі трансформації вимагають shuffle, дії запускають обчислення

- Вузькі трансформації
- map
- filter
- flatMap
- select
- withColumn
- union
- Кожна партиція рахується незалежно, без мережі. Spark зливає їх в один stage.
- Широкі трансформації
- groupBy
- reduceByKey
- join
- distinct
- orderBy
- repartition
- Потребують shuffle: дані з усіх партицій переходять мережею. Тут закінчується stage.
- Дії
- count
- collect
- show
- take
- reduce
- write
- Запускають job і повертають результат driver або пишуть його у сховище.

## Слайд 15 · Найдорожчі операції переміщують дані між вузлами


| Операція | Тип | Shuffle | Особливість |
|---|---|---|---|
| groupByKey | широка | так | Пересилає всі значення ключа; ризик нестачі пам'яті |
| reduceByKey | широка | так | Спершу агрегує в партиції, тому shuffle менший |
| join | широка | так* | *Без shuffle, якщо мала таблиця йде через broadcast |
| cache / persist | лінива | ні | Зберігає дані в пам'яті після першої дії |
| repartition(n) | широка | так | Рівномірно перерозподіляє дані, n більше або менше |
| coalesce(n) | вузька | ні | Лише зменшує кількість партицій, зливаючи сусідні |
| collect | дія | — | Тягне всі дані на driver; лише для малих результатів |

## Слайд 16 · cache пришвидшує повторні читання, coalesce зменшує партиції без shuffle

- cache / persist
- val users = spark.read.parquet("users")
- .filter($"active").cache()
- users.count() // читає і кешує
- users.groupBy("city")
- .count().show() // з пам'яті
- cache() для даних, які читаєте двічі й більше
- persist(MEMORY_AND_DISK) якщо дані не вміщаються в RAM
- unpersist() звільняє пам'ять executors
- coalesce vs repartition
- coalesce(2) · без shuffle
- P0
- P1
- P2
- P3
- P0
- P1
- repartition(2) · shuffle
- P0
- P1
- P2
- P3
- P0
- P1
- coalesce(n) перед записом, щоб не створювати тисячі дрібних файлів
- repartition(n) коли партиції нерівні або треба більше паралелізму

## Слайд 17 · Робота починається зі SparkSession

- libraryDependencies += // build.sbt
- "org.apache.spark" %% "spark-sql" % "4.0.0"
- import org.apache.spark.sql.SparkSession // 1
- object App {
- def main(args: Array[String]): Unit = {
- val spark = SparkSession.builder() // 2
- .appName("FirstApp") // 3
- .master("local[*]") // 4
- .getOrCreate()
- val df = spark.read
- .option("header", "true")
- .csv("data.csv") // 5
- df.show(5)
- spark.stop() // 6
- }
- }
- 1 Імпорт — точки входу Spark SQL
- 2 builder() — збирає налаштування сесії
- 3 appName — ім'я застосунку в Spark UI
- 4 local[*] — усі ядра локально; на кластері master задає spark-submit
- 5 read.csv — читає файл у DataFrame
- 6 stop() — звільняє ресурси кластера

## Слайд 18 · Підсумки

- 01
- Пам'ять і лінивий DAG
- Spark не пише проміжні дані на диск і оптимізує весь план до запуску
- 02
- Driver і executors
- driver ділить job на stages і tasks, executors на workers їх виконують
- 03
- Вибір API
- DataFrame за замовчуванням, Dataset для типів у Scala, RDD для низького рівня
- 04
- Менше shuffle
- reduceByKey, broadcast join, coalesce перед записом, cache для повторних читань

