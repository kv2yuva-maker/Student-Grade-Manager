students = []


def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    elif mark >= 70:
        return 'C'
    elif mark >= 60:
        return 'D'
    else:
        return 'E'


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    while True:
        try:
            mark = int(input("Enter student mark (0-100): "))
            if 0 <= mark <= 100:
                break
            else:
                print("Mark must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    grade = get_grade(mark)
    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }
    students.append(student)
    print("Student added successfully!")


def show_results():
    if not students:
        print("No student records found!")
        return

    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("\nSTUDENT GRADE SUMMARY")
    print("-" * 40)
    print(f"{'Name':<15}{'Mark':<10}{'Grade'}")
    print("-" * 40)
    for student in students:
        print(
            f"{student['name']:<15}"
            f"{student['mark']:<10}"
            f"{student['grade']}"
        )
    print("-" * 40)    
    print(f"Average Mark : {average:.2f}")
    print(f"Highest Mark : {highest}")
    print(f"Lowest Mark  : {lowest}")
while True:
    print("\nSTUDENT RESULT REPORT")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_results()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Try again.")
    