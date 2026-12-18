num = 12
if num > 0:
    print("if statement:", num, "is positive")

if num % 2 == 0:
    print("if..else statement:", num, "is even")
else:
    print("if..else statement:", num, "is odd")

marks = 78
if marks >= 75:
    print("if..elif..else statement: Distinction")
elif marks >= 60:
    print("if..elif..else statement: First Class")
elif marks >= 40:
    print("if..elif..else statement: Pass")
else:
    print("if..elif..else statement: Fail")

age = 20
has_voter_id = True
if age >= 18:
    if has_voter_id:
        print("nested if statement: Eligible to vote")
    else:
        print("nested if statement: Apply for voter ID first")
else:
    print("nested if statement: Underage")
