students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    branch = input("Enter branch: ")

    student = {
        "name": name,
        "roll_no": roll_no,
        "branch": branch
    }

    students.append(student)
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found.\n")
        return

    for s in students:
        print(f"Name: {s['name']}, Roll No: {s['roll_no']}, Branch: {s['branch']}")
    print()

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice\n")
