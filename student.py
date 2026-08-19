"""
student.py
-----------
Defines the Student class used to represent a single student record.
"""


class Student:
    """Represents a single student with roll number, name, age, and marks."""

    def __init__(self, roll_no, name, age, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.marks = marks

    def to_dict(self):
        """Convert the Student object into a dictionary (for JSON storage)."""
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "marks": self.marks,
        }

    @staticmethod
    def from_dict(data):
        """Create a Student object from a dictionary (loaded from JSON)."""
        return Student(
            roll_no=data.get("roll_no"),
            name=data.get("name"),
            age=data.get("age"),
            marks=data.get("marks"),
        )

    def __str__(self):
        return (
            f"Roll No: {self.roll_no} | Name: {self.name} | "
            f"Age: {self.age} | Marks: {self.marks}"
        )