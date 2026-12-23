# Task 1:

from functools import reduce

students = {
    "Sanjna": (85, 78, 90, 88),
    "Jay": (92, 89, 95, 91),
    "Neha": (65, 70, 55, 60),
    "Vishal": (35, 45, 38, 50),
    "Sana": (75, 80, 72, 85)
}

def get_total(marks):

    total = 0

    for mark in marks:
        total = total + mark

    return total

print("Student Total Marks: ")

for name, marks in students.items():

    total = get_total(marks)

    print(name, ":", total)




 # Task 2:

def get_grade(percentage):

    if percentage >= 75:
        return "A"

    elif percentage >= 60:
        return "B"

    elif percentage >= 40:
        return "C"

    else:
        return "F"


def get_result(marks):

    total = get_total(marks)

    percentage = (total / 400) * 100

    grade = get_grade(percentage)

    return total, percentage, grade

print("\n-------- STUDENTS RESULT REPORT ----------")

for name, marks in students.items():

    total, percentage, grade = get_result(marks)

    print(name, "- Total:", total,
          "Percentage:", percentage,
          "Grade:", grade)



# Task 4:

totals = []

for name, marks in students.items():

    totals.append(get_total(marks))


highest_total = reduce(lambda a, b: a if a > b else b, totals)

print("\n----- TOPPER -----")

for name, marks in students.items():

    if get_total(marks) == highest_total:

        print("Topper Name:", name)

        print("Highest Total:", highest_total)