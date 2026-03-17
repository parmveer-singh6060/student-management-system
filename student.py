class Student:
    def __init__(self,roll_no,name,marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "marks": self.marks
        }

    @classmethod
    def from_dict(cls, data): # here cls = Student class
        return cls(data["roll"], data["name"], data["marks"]) # converts dictionary → object