# student_manager.py
import json
import logging
from student import Student

# ─── Logging setup ────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)-8s | %(message)s',
    handlers=[
        logging.FileHandler("student_manager.log", encoding='utf-8'),
        logging.StreamHandler()           # also show in console
    ]
)

logger = logging.getLogger(__name__)

class StudentManager:
    def __init__(self):
        self.students = []           # fixed: plural name
        self.load_students()

    def add_student(self, roll_no, name, marks):
        try:
            roll_no = int(roll_no)
            marks = int(marks)

            # Prevent duplicate roll number
            if any(s.roll_no == roll_no for s in self.students):
                logger.warning("Attempted to add duplicate roll number: %d", roll_no)
                print("Error: Roll number already exists!")
                return False

            # Create and add
            student = Student(roll_no, name, marks)
            self.students.append(student)
            self.save_students()

            logger.info("Student added: roll=%d, name=%s, marks=%d", roll_no, name, marks)
            print("Student added successfully!")
            return True

        except ValueError as e:
            logger.error("Invalid input in add_student: %s", str(e))
            print("Error: Roll number and marks must be numbers.")
            return False
        except Exception as e:
            logger.exception("Unexpected error while adding student")
            print("Something went wrong. Check log.")
            return False

    def display_students(self):
        if not self.students:
            print("No students to display.")
            return

        print("\n" + "-"*60)
        print(f"{'Roll No':8} {'Name':22} {'Marks':6} {'Percentage':12}")
        print("-"*60)

        for s in self.students:
            print(f"{s.roll_no:8d} {s.name:22} {s.marks:6d} {s.get_percentage():10.2f}%")
        print("-"*60)

    def search_student(self, roll_no):
        try:
            roll_no = int(roll_no)
            for student in self.students:
                if student.roll_no == roll_no:
                    print("Student found:")
                    print(student)
                    logger.info("Student searched: roll=%d found", roll_no)
                    return

            print("Student not found.")
            logger.info("Student searched: roll=%d not found", roll_no)

        except ValueError:
            print("Roll number must be an integer.")
        except Exception as e:
            logger.exception("Error during search_student")
            print("Search failed.")

    def update_student(self, roll_no):
        try:
            roll_no = int(roll_no)
            for student in self.students:
                if student.roll_no == roll_no:
                    print("Current details:", student)
                    name = input("Enter new name (leave blank to keep current): ").strip()
                    marks = input("Enter new marks (leave blank to keep current): ").strip()

                    if name:
                        student.name = name
                    if marks:
                        student.marks = int(marks)

                    self.save_students()
                    print("Student updated successfully!")
                    logger.info("Student updated: roll=%d, new_name=%s, new_marks=%s", roll_no, name or "unchanged", marks or "unchanged")
                    return

            print("Student not found.")
            logger.warning("Update failed - roll=%d not found", roll_no)

        except ValueError as e:
            logger.error("Invalid input in update_student: %s", str(e))
            print("Error: Marks must be a number.")
        except Exception as e:
            logger.exception("Error during update_student")
            print("Update failed.")
    def delete_student(self, roll_no):
        try:
            roll_no = int(roll_no)
            for i, student in enumerate(self.students):
                if student.roll_no == roll_no:
                    removed = self.students.pop(i)
                    self.save_students()
                    print("Student deleted successfully!")
                    logger.info("Student deleted: roll=%d, name=%s", roll_no, removed.name)
                    return

            print("Student not found.")
            logger.warning("Delete failed - roll=%d not found", roll_no)

        except ValueError:
            print("Roll number must be an integer.")
        except Exception as e:
            logger.exception("Error during delete")
            print("Delete failed.")

    def load_students(self):
        try:
            with open("student.json", "r", encoding="utf-8") as file:
                data = json.load(file)
                self.students = []  # clear old list
                for item in data:
                    student = Student.from_dict(item)
                    self.students.append(student)
            logger.info("Loaded %d students from file", len(self.students))
        except FileNotFoundError:
            logger.info("No student.json found → starting with empty list")
        except json.JSONDecodeError:
            logger.error("student.json is corrupted or empty")
            print("Warning: student.json file is invalid.")
        except Exception as e:
            logger.exception("Failed to load students")
            print("Could not load students. Starting empty.")

    def save_students(self):
        try:
            data = [student.to_dict() for student in self.students]
            with open("student.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
            logger.info("Saved %d students to file", len(self.students))
        except Exception as e:
            logger.exception("Failed to save students")
            print("Error: Could not save data.")