class Student_vldg:
    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
    
    def display_student_vldg(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)

student1_vldg = Student_vldg("Maria", "2023-001", "BSIS")
student1_vldg.display_student_vldg()
