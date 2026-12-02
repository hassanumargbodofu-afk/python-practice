def get_grade(score):
    if score > 100 or score < 0:
        return "Invalid score (must be between 0 and 100)"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

name = input("Enter your name: ")
score = int(input("Enter your score: "))
grade = get_grade(score)

print(f"{name}, your grade is: {grade}")

