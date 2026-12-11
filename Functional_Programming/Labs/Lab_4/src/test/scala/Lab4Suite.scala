import org.scalatest.funsuite.AnyFunSuite

class Lab4Suite extends AnyFunSuite:
    val platform = new Platform(sampleStudents, sampleCourses, Nil)

    test("Student.apply: коректні дані дають Some, порожнє ім'я дає None") {
        assert(Student(1, "Олена", "ШІ-21").isDefined)
        assert(Student(2, "", "ШІ-21").isEmpty)
        assert(Student(0, "Іван", "ШІ-21").isEmpty)
    }

    test("порожній конструктор Platform дає порожню платформу") {
        assert(new Platform().enrollments.isEmpty)
    }

    test("enroll: запис додається, вихідна платформа не змінюється") {
        val result = platform.enroll(1, 10)
        assert(result.map(_.enrollments.size) == Right(1))
        assert(platform.enrollments.isEmpty)
    }

    test("enroll: невідомий студент і невідомий курс") {
        assert(platform.enroll(9, 10).left.toOption == Some(UnknownStudent(9)))
        assert(platform.enroll(1, 99).left.toOption == Some(UnknownCourse(99)))
    }

    test("enroll: повторний запис і переповнений курс") {
        val twice = platform.enroll(1, 10).flatMap(_.enroll(1, 10))
        assert(twice.left.toOption == Some(AlreadyEnrolled))
        val full = platform.enroll(1, 10).flatMap(_.enroll(2, 10)).flatMap(_.enroll(3, 10))
        assert(full.left.toOption == Some(CourseFull))
    }

    test("drop звільняє місце на курсі") {
        val result = for
            a <- platform.enroll(1, 10)
            b <- a.enroll(2, 10)
            c <- b.drop(1, 10)
            d <- c.enroll(3, 10)
        yield d
        assert(result.isRight)
    }

    test("addAssessment: некоректний бал і відсутній запис") {
        val enrolled = platform.enroll(1, 10).toOption.get
        assert(enrolled.addAssessment(1, 10, Exam(120)).left.toOption == Some(InvalidScore(120)))
        assert(enrolled.addAssessment(2, 10, Exam(80)).left.toOption == Some(NotEnrolled))
    }

    test("GradeScale.raw: зважене середнє наявних оцінок") {
        assert(GradeScale.raw(List(Exam(100), Homework(50))) == (0.5 * 100 + 0.2 * 50) / 0.7)
        assert(GradeScale.raw(Nil) == 0)
    }

    test("GradeScale.level: межі рівнів") {
        assert(GradeScale.level(88) == Excellent)
        assert(GradeScale.level(70) == Good)
        assert(GradeScale.level(50) == Pass)
        assert(GradeScale.level(49.9) == Fail)
    }

    test("лінеаризація: порядок with змінює результат") {
        assert((new BaseGrade with Cap100 with Curve).finalGrade(98) == 100)
        assert((new BaseGrade with Curve with Cap100).finalGrade(98) == 103)
    }

    test("лінеаризація: LatePenalty і Curve не комутують") {
        assert((new BaseGrade with LatePenalty with Curve).finalGrade(80) == 76.5)
        assert((new BaseGrade with Curve with LatePenalty).finalGrade(80) == 77)
    }

    test("complete, average, ranking і levels") {
        val result = for
            a <- platform.enroll(1, 10)
            b <- a.enroll(2, 10)
            c <- b.addAssessment(1, 10, Exam(90))
            d <- c.addAssessment(2, 10, Exam(50))
            e <- d.complete(1, 10, new BaseGrade)
            f <- e.complete(2, 10, new BaseGrade)
        yield f
        val done = result.toOption.get
        assert(done.average(10) == Some(70.0))
        assert(done.average(11).isEmpty)
        assert(done.ranking.map(_._1.id) == List(1, 2))
        assert(done.levels == Map(Excellent -> 1, Pass -> 1))
    }

    test("coursesOf повертає курси викладача") {
        assert(platform.coursesOf(Teacher(2, "Коваль")).map(_.id) == List(11))
    }
