class Student:
    def __init__(self,roll_no,name,marks):
        if not isinstance(roll_no, int) or roll_no <= 0:
            raise ValueError("Roll number must be a positive integer.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if not isinstance(marks, (int, float)):
            raise ValueError("Marks must be a number.")
        if marks < 0 or marks > 500:
            raise ValueError("Marks must be between 0 and 500.")
        self.roll_no = roll_no
        self.name = name.strip()
        self.marks = marks

    def get_percentage(self):
        return self.marks / 500 * 100

    def __str__(self):
        perc = self.get_percentage()
        return (f"Roll No: {self.roll_no:4d} | "
                f"Name: {self.name:20} | "
                f"Marks: {self.marks:3d}/500 | "
                f"Percentage: {perc:5.2f}%")
    def __repr__(self):
        # Helpful when printing list of students or debugging
        return f"Student(roll_no={self.roll_no}, name='{self.name}', marks={self.marks})"
    

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "marks": self.marks
        }

    @classmethod
    def from_dict(cls, data): # here cls = Student class
      try:
          return cls(
              roll_no = data["roll_no"],
              name = data["name"],
              marks = data["marks"]
          )
      except (KeyError, TypeError) as e:
            raise ValueError(f"Invalid data format for Student: {e}")
    

    # if we dont create @classmethod then we have to create student object first and then call from_dict method on that object which is not efficient and also not logical because we are creating an object just to call a method which is supposed to create an object. By using @classmethod we can call from_dict method directly on the class without creating an object first.