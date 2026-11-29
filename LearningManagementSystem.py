class LearningManagementSystem:
    def __init__(self):
        self.students = []
        self.courses = []

     # 1. Method remove_student
    def remove_student(self, student):
        self.students.remove(student)
        
    # 2. Method remove_course
    def remove_course(self, course):
        self.courses.remove(course)

    # 3. Method add_teacher
    def add_teacher(self, teacher):
        pass