class DefaultDemo:
    def __init__(self):
        self.message = "Initialized by Default Constructor"

class ParameterizedDemo:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

class StudentBox:
    def __init__(self, name="Guest", roll_no=0, marks=0.0):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Roll No: {self.roll_no}, Marks: {self.marks}")

d = DefaultDemo()
print(d.message)

p = ParameterizedDemo("Aarav", 101)
print(f"Parameterized -> Name: {p.name}, Roll No: {p.roll_no}")

print("Constructor Overloading via default arguments:")
s1 = StudentBox()
s2 = StudentBox("Diya", 102)
s3 = StudentBox("Rohan", 103, 91.5)
s1.display()
s2.display()
s3.display()
