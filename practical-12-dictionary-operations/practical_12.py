student = {"roll_no": 101, "name": "Aarav", "branch": "CO", "marks": 88}
print("Created Dictionary:", student)

print("Access name:", student["name"])
print("Access marks via get():", student.get("marks"))

student["marks"] = 92
student["semester"] = 4
print("Updated Dictionary:", student)

del student["branch"]
print("After deleting branch:", student)

print("Looping through Dictionary:")
for key, value in student.items():
    print(f"  {key}: {value}")

keys_list = ["id", "subject", "credits"]
values_list = [314004, "Python Programming", 3]
from_lists = dict(zip(keys_list, values_list))
print("Dictionary created from lists:", from_lists)

del student
print("Original dictionary deleted")
