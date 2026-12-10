from lib.student import Student

def test_student_instantiates():
    student = Student('Mia')

    assert student.name == 'Mia'
    assert student.submissions == []

def test_student_can_add_submission():
    student = Student('Mia')

    student.add_submission('tdd-a-class')

    assert student.submissions == ['tdd-a-class']

def test_student_can_count_submissions():
    student = Student('Mia')

    student.add_submission('tdd-a-class')
    student.add_submission('password-validator')

    assert student.count_submissions() == 2
