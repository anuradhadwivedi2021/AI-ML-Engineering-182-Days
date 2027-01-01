# Mini Project - Student Management System

students = {}

while True:
    print("\n1. Add or Update Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Student name: ").strip()
        marks = input("Marks: ")

        if name and marks.isdigit() and 0 <= int(marks) <= 100:
            students[name] = int(marks)
            print("Student saved")
        else:
            print("Invalid name or marks")

    elif choice == "2":
        for name, marks in students.items():
            print(name, marks)

    elif choice == "3":
        name = input("Student name: ")
        print(students.get(name, "Student not found"))

    elif choice == "4":
        name = input("Student name: ")

        if name in students:
            del students[name]
            print("Student deleted")
        else:
            print("Student not found")

    elif choice == "5":
        break

    else:
        print("Invalid choice")
