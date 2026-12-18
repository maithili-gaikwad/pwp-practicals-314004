def get_grade(percentage):
    if percentage >= 75:
        return "Distinction"
    if percentage >= 60:
        return "First Class"
    if percentage >= 40:
        return "Pass"
    return "Fail"
