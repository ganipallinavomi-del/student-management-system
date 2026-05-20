# Student Management System

students = []

def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    branch = input("Enter Branch: ")

    student = {
        "Name": name,
        "Roll Number": roll,
        "Branch": branch
    }

    students.append(student)
    print("✅ Student Added Successfully!\n")


def view_students():
    if len(students) == 0:
        print("❌ No Students Found\n")
    else:
        print("\n📋 Student Details")
        for student in students:
            print(student)
        print()


def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["Roll Number"] == roll:
            students.remove(student)
            print("✅ Student Deleted Successfully!\n")
            return

    print("❌ Student Not Found\n")


while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        print("👋 Exiting Program")
        break

    else:
        print("❌ Invalid Choice\n")