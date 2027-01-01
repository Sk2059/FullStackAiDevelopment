
from delete import delete_student
from update import update_student
from insert import  add_student
from retrieve import  get_all_students, get_student_by_id




while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Find Student By ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter name: ")
        email = input("Enter email: ")
        age = int(input("Enter age: "))
        city = input("Enter city: ")

        add_student(name, email, age, city)

    elif choice == "2":

        students = get_all_students()

        for student in students:
            print(student)

    elif choice == "3":

        student_id = int(input("Enter student ID: "))

        student = get_student_by_id(student_id)

        if student:
            print(student)
        else:
            print("Student not found.")

    elif choice == "4":

        student_id = int(input("Enter student ID: "))

        name = input("Enter new name: ")
        email = input("Enter new email: ")
        age = int(input("Enter new age: "))
        city = input("Enter new city: ")

        update_student(student_id, name, email, age, city)

    elif choice == "5":

        student_id = int(input("Enter student ID: "))

        delete_student(student_id)

    elif choice == "6":

        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
