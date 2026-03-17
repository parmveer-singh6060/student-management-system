from student_manager import StudentManager
manager = StudentManager()

while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll_no = input("Enter roll number: ")
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))
        manager.add_student(roll_no, name, marks)
    elif choice == "2":
        manager.display_students()
    elif choice == "3":
        roll_no = input("Enter roll number to search: ")
        manager.search_student(roll_no)
    elif choice == "4":
        roll_no = input("Enter roll number to update: ")
        manager.update_student(roll_no)
    elif choice == "5":
        roll_no = input("Enter roll number to delete: ")
        manager.delete_student(roll_no)
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")