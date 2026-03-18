# main.py
from student_manager import StudentManager

def main():
    # Create the manager object once (at the start of the program)
    manager = StudentManager()

    print("=====================================")
    print("   Welcome to Student Management System")
    print("=====================================")

    while True:
        print("\nMenu:")
        print("  1. Add Student")
        print("  2. Display All Students")
        print("  3. Search Student by Roll No")
        print("  4. Update Student")
        print("  5. Delete Student")
        print("  6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            try:
                roll_no = input("Enter roll number: ").strip()
                name = input("Enter student name: ").strip()
                marks = input("Enter total marks (out of 500): ").strip()

                # We let add_student handle the conversion & validation
                success = manager.add_student(roll_no, name, marks)
                if success:
                    print("→ Student added successfully!")
            except KeyboardInterrupt:
                print("\nOperation cancelled.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            manager.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ").strip()
            manager.search_student(roll_no)

        elif choice == "4":
            roll_no = input("Enter roll number to update: ").strip()
            manager.update_student(roll_no)

        elif choice == "5":
            roll_no = input("Enter roll number to delete: ").strip()
            manager.delete_student(roll_no)

        elif choice == "6":
            print("\nThank you for using the Student Management System.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

# This is the standard way to run the program
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram terminated by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")