students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    students.append({"name": name, "roll": roll})
    print("Student added successfully!")

def view_students():
    for student in students:
        print(student)
def search_student():
    roll = input("Enter roll number to search:")
    for student in students:
        if student["roll"] == roll:
            print("Student Found!")
            print(student)
            return
    print("Student not found!")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    print("4. Search Student")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    elif choice == "4":
        search_student()
    else:
        print("Invalid choice")