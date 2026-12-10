from lib.coach import Coach
from lib.student import Student
from unittest.mock import Mock, call

def test_coach_instantiates():
    coach = Coach('Eddie')

    assert coach.name == 'Eddie'
    assert coach.students == []

def test_coach_can_add_student():
    coach = Coach('Eddie')

    student = Mock()

    coach.add_student(student)

    assert coach.students == [student]

def test_coach_can_count_learners_submissions_mock():
    coach = Coach('Eddie')

    student = Mock()
    student_2 = Mock()

    coach.add_student(student)
    coach.add_student(student_2)

    student.count_submissions.return_value = 3
    student_2.count_submissions.return_value = 7

    assert coach.count_submissions() == 10

def test_coach_can_count_learners_submissions_real():
    coach = Coach('Eddie')

    student = Student('Harry')
    student_2 = Student('Jane')

    coach.add_student(student)
    coach.add_student(student_2)

    student.add_submission('tdd-a-class')
    student.add_submission('password-validator')

    student_2.add_submission('password-validator')


    assert coach.count_submissions() == 3

def test_coach_can_get_learners_names():
    coach = Coach('Eddie')

    student = Mock()
    student_2 = Mock()

    student.name = 'Xiao'
    student_2.name = 'Jack'

    coach.add_student(student)
    coach.add_student(student_2)


    assert coach.print_student_names() == 'Xiao, Jack'

def test_coach_can_upload_submissions_for_learners():
    coach = Coach('Eddie')

    student = Mock()
    student_2 = Mock()

    coach.add_student(student)
    coach.add_student(student_2)

    coach.upload_submission_for_students('hunor-exercise')

    student.add_submission.assert_called_once_with('hunor-exercise')
    student_2.add_submission.assert_called_once_with('hunor-exercise')
    
    assert student.add_submission.call_count == 1
    assert student.add_submission.call_args == call('hunor-exercise')

    assert student_2.add_submission.call_count == 1
    assert student_2.add_submission.call_args == call('hunor-exercise')