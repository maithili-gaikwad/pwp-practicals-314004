def student_info(name, roll_no):
    print(f"Positional/Keyword -> Name: {name}, Roll No: {roll_no}")

def power(base, exponent=2):
    return base ** exponent

def total_marks(*marks):
    return sum(marks)

def show_profile(**details):
    for key, val in details.items():
        print(f"  {key}: {val}")

student_info("Rohan", 105)
student_info(roll_no=106, name="Sneha")
print("Default argument power(5):", power(5))
print("Explicit argument power(5, 3):", power(5, 3))
print("Variable length *args sum:", total_marks(78, 85, 92, 88))
print("Variable length **kwargs:")
show_profile(name="Aarav", semester=4, course="Python")
