
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def student_analyzer():
    name = input("Enter student name: ")

    subjects = ["Python", "Maths", "English", "Science", "Computer"]
    marks = []

    for subject in subjects:
        mark = float(input("Enter " + subject + " marks: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter between 0 and 100.")
            return

        marks.append(mark)

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)

    result = "PASS" if all(m >= 35 for m in marks) else "FAIL"

    report = {
        "Name": name,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Result": result
    }

    print("\n----- STUDENT PERFORMANCE REPORT -----")
    for key, value in report.items():
        print(key, ":", value)


student_analyzer()
