students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    branch = input("Enter student branch: ")
    marks = input("Enter student marks: ")
    student = {
        "name": name,
        "age": age,
        "branch": branch,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!")


def search_student():

    search_name = input("Enter student name: ").lower()

    for student in students:

        if student["name"].lower() == search_name:
            print("Student found:")
            print(student)
            return

    print("Student not found")


def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:
            print(student)

def delete_student():
    delete_name = input("Enter student name: ").lower()

    for student in students:

        if student["name"].lower() == delete_name:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found")



while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    else:
        print("Invalid choice")


