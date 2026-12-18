class Person:
    def __init__(self, name):
        self.name = name

    def show_person(self):
        print("Person:", self.name)

class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def show_student(self):
        self.show_person()
        print("Roll No:", self.roll_no)

class GraduateStudent(Student):
    def __init__(self, name, roll_no, project):
        super().__init__(name, roll_no)
        self.project = project

    def show_graduate(self):
        self.show_student()
        print("Project:", self.project)

class Sports:
    def sport_skill(self):
        return "Badminton"

class Academics:
    def academic_score(self):
        return 92

class AllRounder(Sports, Academics):
    def summary(self):
        print("Multiple Inheritance -> Sport:", self.sport_skill(), "| Score:", self.academic_score())

print("Single Inheritance:")
s = Student("Aarav", 101)
s.show_student()

print("\nMultilevel Inheritance:")
g = GraduateStudent("Diya", 102, "AI Attendance")
g.show_graduate()

print("\nMultiple Inheritance:")
ar = AllRounder()
ar.summary()
