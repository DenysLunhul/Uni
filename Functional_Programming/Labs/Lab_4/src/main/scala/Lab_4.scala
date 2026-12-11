trait Identifiable:
    val id: Int

case class Teacher(id: Int, name: String) extends Identifiable

case class Course(id: Int, title: String, teacherId: Int, capacity: Int) extends Identifiable

class Student private (val id: Int, val name: String, val group: String) extends Identifiable:
    override def toString: String = s"$name ($group)"

object Student:
    def apply(id: Int, name: String, group: String): Option[Student] =
        if id > 0 && name.nonEmpty && group.nonEmpty then Some(new Student(id, name, group)) else None

sealed trait Assessment:
    def score: Double

case class Exam(score: Double) extends Assessment
case class Homework(score: Double) extends Assessment
case class Project(score: Double) extends Assessment

sealed trait Status
case object Active extends Status
case object Dropped extends Status
case class Completed(grade: Double) extends Status

sealed trait EnrollError
case class UnknownStudent(id: Int) extends EnrollError
case class UnknownCourse(id: Int) extends EnrollError
case object CourseFull extends EnrollError
case object AlreadyEnrolled extends EnrollError
case object NotEnrolled extends EnrollError
case class InvalidScore(score: Double) extends EnrollError

sealed trait Level
case object Fail extends Level
case object Pass extends Level
case object Good extends Level
case object Excellent extends Level

case class Enrollment(studentId: Int, courseId: Int, assessments: List[Assessment], status: Status)

trait GradeCalc:
    def finalGrade(raw: Double): Double

class BaseGrade extends GradeCalc:
    def finalGrade(raw: Double): Double = raw

trait Curve extends GradeCalc:
    abstract override def finalGrade(raw: Double): Double = super.finalGrade(raw + 5)

trait LatePenalty extends GradeCalc:
    abstract override def finalGrade(raw: Double): Double = super.finalGrade(raw * 0.9)

trait Cap100 extends GradeCalc:
    abstract override def finalGrade(raw: Double): Double = super.finalGrade(math.min(raw, 100))

object GradeScale:
    def weight(assessment: Assessment): Double = assessment match
        case Exam(_) => 0.5
        case Homework(_) => 0.2
        case Project(_) => 0.3

    def raw(assessments: List[Assessment]): Double =
        val totalWeight = assessments.foldLeft(0.0)(_ + weight(_))
        if totalWeight == 0 then 0 else assessments.foldLeft(0.0)((sum, a) => sum + weight(a) * a.score) / totalWeight

    def level(grade: Double): Level = grade match
        case g if g >= 88 => Excellent
        case g if g >= 70 => Good
        case g if g >= 50 => Pass
        case _ => Fail

class Platform(val students: List[Student], val courses: List[Course], val enrollments: List[Enrollment]):
    def this() = this(Nil, Nil, Nil)

    private def find(studentId: Int, courseId: Int): Either[EnrollError, Enrollment] =
        enrollments.find(e => e.studentId == studentId && e.courseId == courseId && e.status != Dropped).toRight(NotEnrolled)

    private def replace(updated: Enrollment): Platform =
        new Platform(students, courses, enrollments.map(e =>
            if e.studentId == updated.studentId && e.courseId == updated.courseId then updated else e))

    def enroll(studentId: Int, courseId: Int): Either[EnrollError, Platform] =
        for
            _ <- students.find(_.id == studentId).toRight(UnknownStudent(studentId))
            course <- courses.find(_.id == courseId).toRight(UnknownCourse(courseId))
            _ <- Either.cond(find(studentId, courseId).isLeft, (), AlreadyEnrolled)
            _ <- Either.cond(enrollments.count(e => e.courseId == courseId && e.status == Active) < course.capacity, (), CourseFull)
        yield new Platform(students, courses, enrollments :+ Enrollment(studentId, courseId, Nil, Active))

    def drop(studentId: Int, courseId: Int): Either[EnrollError, Platform] =
        find(studentId, courseId).map(e => replace(e.copy(status = Dropped)))

    def addAssessment(studentId: Int, courseId: Int, assessment: Assessment): Either[EnrollError, Platform] =
        for
            enrollment <- find(studentId, courseId)
            _ <- Either.cond(assessment.score >= 0 && assessment.score <= 100, (), InvalidScore(assessment.score))
        yield replace(enrollment.copy(assessments = enrollment.assessments :+ assessment))

    def complete(studentId: Int, courseId: Int, calc: GradeCalc): Either[EnrollError, Platform] =
        find(studentId, courseId).map(e =>
            replace(e.copy(status = Completed(calc.finalGrade(GradeScale.raw(e.assessments))))))

    def grades(courseId: Int): List[Double] =
        enrollments.filter(_.courseId == courseId).collect { case Enrollment(_, _, _, Completed(grade)) => grade }

    def average(courseId: Int): Option[Double] =
        val list = grades(courseId)
        if list.isEmpty then None else Some(list.sum / list.size)

    def ranking: List[(Student, Double)] =
        students.flatMap(student =>
            val own = enrollments.filter(_.studentId == student.id).collect { case Enrollment(_, _, _, Completed(grade)) => grade }
            if own.isEmpty then None else Some(student -> own.sum / own.size)
        ).sortBy(-_._2)

    def levels: Map[Level, Int] =
        enrollments.collect { case Enrollment(_, _, _, Completed(grade)) => GradeScale.level(grade) }
            .groupBy(identity).map((level, list) => level -> list.size)

    def coursesOf(teacher: Teacher): List[Course] =
        courses.filter(_.teacherId == teacher.id)

val sampleTeachers: List[Teacher] = List(Teacher(1, "Петренко"), Teacher(2, "Коваль"))

val sampleCourses: List[Course] = List(
    Course(10, "Функційне програмування", 1, 2),
    Course(11, "Бази даних", 2, 5))

val sampleStudents: List[Student] = List(
    Student(1, "Олена", "ШІ-21"),
    Student(2, "Іван", "ШІ-21"),
    Student(3, "Марія", "ШІ-22"),
    Student(0, "", "ШІ-22")).flatten

def describe(result: Either[EnrollError, Platform]): String =
    result.fold(error => s"помилка: $error", platform => s"ок, записів: ${platform.enrollments.size}")

@main def main(): Unit =
    val empty = new Platform(sampleStudents, sampleCourses, Nil)
    val requests = List((1, 10), (2, 10), (3, 10), (1, 11), (1, 10), (9, 10))
    val (enrolled, errors) = requests.foldLeft((empty, List.empty[EnrollError])) { case ((platform, errs), (studentId, courseId)) =>
        platform.enroll(studentId, courseId) match
            case Right(next) => (next, errs)
            case Left(error) => (platform, errs :+ error)
    }
    println(s"Студентів: ${sampleStudents.size}, записів: ${enrolled.enrollments.size}, відмов: $errors")

    val graded = for
        a <- enrolled.addAssessment(1, 10, Exam(98))
        b <- a.addAssessment(1, 10, Homework(100))
        c <- b.addAssessment(2, 10, Exam(70))
        d <- c.addAssessment(2, 10, Project(60))
        e <- d.addAssessment(1, 11, Project(95))
    yield e
    println(s"Оцінювання: ${describe(graded)}")
    println(s"Некоректна оцінка: ${describe(enrolled.addAssessment(1, 10, Exam(120)))}")

    val strict = new BaseGrade with Cap100 with Curve
    val lenient = new BaseGrade with Curve with Cap100
    val late = new BaseGrade with LatePenalty with Curve
    println(s"Для 98: with Cap100 with Curve = ${strict.finalGrade(98)}, with Curve with Cap100 = ${lenient.finalGrade(98)}")
    println(s"Для 80: with LatePenalty with Curve = ${late.finalGrade(80)}")

    val finished = for
        platform <- graded
        a <- platform.complete(1, 10, strict)
        b <- a.complete(2, 10, lenient)
        c <- b.complete(1, 11, late)
    yield c

    finished.foreach { platform =>
        println(s"Середній бал курсу 10: ${platform.average(10)}")
        println(s"Середній бал курсу 11: ${platform.average(11)}")
        println(s"Рейтинг: ${platform.ranking}")
        println(s"Рівні: ${platform.levels}")
        println(s"Курси викладача: ${platform.coursesOf(sampleTeachers.head).map(_.title)}")
    }

