from student import Student

class StudentManager:

    def __init__(self):
        self.student = []
        self.load_students()

    def add_student(self,roll_no,name,marks):
        student = Student(roll_no,name,marks)
        self.student.append(student)
        self.save_students()
        print("""Student added successfully!""")
    def display_students(self):
        if not self.student:
            print("No students to display.")
            return
        for student in self.student:
            print(f"Roll No: {student.roll_no}, Name: {student.name}, Marks: {student.marks}")
    def search_student(self,roll_no):
        for student in self.student:
            if student.roll_no == roll_no:
                print(f"Roll No: {student.roll_no}, Name: {student.name}, Marks: {student.marks}")
                return
        print("Student not found.")
    def update_student(self,roll_no):
        for student in self.student:
            if student.roll_no == roll_no:
                name = input("Enter new name: ")
                marks = int(input("Enter new marks: "))
                self.save_students()
                student.name = name
                student.marks = marks
                print("Student updated successfully!")
                return
        print("Student not found.")

    def delete_student(self,roll_no):
        for student in self.student:
            if student.roll_no == roll_no:
                self.student.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return
        print("Student not found.")

    def load_students(self):
        try:
            with open("student.json","r") as file:
                data = json.load(file)

                for item in data:
                    student = Student.from_dict(item)
                    self.student.append(student)
        except FileNotFoundError:
            pass
    def save_students(self):
        data = []
        for student in self.student:
            data.append(student.to_dict())
        with open("student.json","w") as file:            json.dump(data,file,indent=4)

import json
from student import Student


