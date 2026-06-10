students = []

number_of_students = int(input("Enter number of students: "))

for i in range(number_of_students):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    attendance = float(input("Enter attendance percentage: "))

    student_data = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student_data)

print("\n----- STUDENT REPORT -----")

highest_marks = 0
topper = ""

total_marks = 0

for student in students:

    print("\nName:", student["name"])
    print("Marks:", student["marks"])
    print("Attendance:", student["attendance"], "%")

    total_marks += student["marks"]

    if student["marks"] > highest_marks:
        highest_marks = student["marks"]
        topper = student["name"]

average_marks = total_marks / number_of_students

print("\nTopper:", topper)
print("Highest Marks:", highest_marks)

print("Average Marks:", average_marks)

print("\nStudents with low attendance:")

for student in students:

    if student["attendance"] < 75:
        print(student["name"])
