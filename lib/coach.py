class Coach():
	def __init__(self, name):
		self.name = name
		self.students = []

	def add_student(self, student):
		self.students.append(student)
	
	def count_submissions(self):
		total = 0

		for student in self.students:
			total += student.count_submissions()

		return total

	def print_student_names(self):
		names = []
		for student in self.students:
			names.append(student.name)

		return ", ".join(names)
		
		# return ", ".join([student.name for student in self.students])
	
	def upload_submission_for_students(self, submission):
		for student in self.students:
			student.add_submission(submission)
