"""
main.py
-------
Entry point for the Student Management System.
Provides a command-line menu to Add, View, Search, Update, and Delete
student records, with persistent storage in students.json.
"""

import json
import os
from student import Student

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.json")


# ---------------------- Data Handling ---------------------- #

def load_students():
    """Load student records from the JSON file into a list of Student objects."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Student.from_dict(item) for item in data]
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_students(students):
    """Save the list of Student objects back into the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students], f, indent=4)


# ---------------------- Core Features ---------------------- #

def add_student(students):
    print("\n--- Add New Student ---")
    roll_no = input("Enter Roll No: ").strip()

    # Prevent duplicate roll numbers
    if any(s.roll_no == roll_no for s in students):
        print(f"❌ A student with Roll No '{roll_no}' already exists.")
        return

    name = input("Enter Name: ").strip()

    age = input("Enter Age: ").strip()
    if not age.isdigit():
        print("❌ Invalid age. Must be a number.")
        return

    marks = input("Enter Marks: ").strip()
    try:
        marks = float(marks)
    except ValueError:
        print("❌ Invalid marks. Must be a number.")
        return

    student = Student(roll_no, name, int(age), marks)
    students.append(student)
    save_students(students)
    print(f"✅ Student '{name}' added successfully.")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("No records found.")
        return

    print(f"{'Roll No':<10}{'Name':<20}{'Age':<6}{'Marks':<8}")
    print("-" * 44)
    for s in students:
        print(f"{s.roll_no:<10}{s.name:<20}{s.age:<6}{s.marks:<8}")


def search_student(students):
    print("\n--- Search Student ---")
    key = input("Enter Roll No or Name to search: ").strip().lower()

    results = [
        s for s in students
        if key == s.roll_no.lower() or key in s.name.lower()
    ]

    if not results:
        print("❌ No matching student found.")
        return

    print(f"\nFound {len(results)} matching record(s):")
    for s in results:
        print(s)


def update_student(students):
    print("\n--- Update Student ---")
    roll_no = input("Enter Roll No of student to update: ").strip()

    student = next((s for s in students if s.roll_no == roll_no), None)
    if not student:
        print("❌ Student not found.")
        return

    print(f"Current details -> {student}")
    print("Leave field blank to keep current value.")

    name = input(f"New Name [{student.name}]: ").strip()
    age = input(f"New Age [{student.age}]: ").strip()
    marks = input(f"New Marks [{student.marks}]: ").strip()

    if name:
        student.name = name
    if age:
        if age.isdigit():
            student.age = int(age)
        else:
            print("⚠️ Invalid age skipped.")
    if marks:
        try:
            student.marks = float(marks)
        except ValueError:
            print("⚠️ Invalid marks skipped.")

    save_students(students)
    print("✅ Student record updated successfully.")


def delete_student(students):
    print("\n--- Delete Student ---")
    roll_no = input("Enter Roll No of student to delete: ").strip()

    student = next((s for s in students if s.roll_no == roll_no), None)
    if not student:
        print("❌ Student not found.")
        return

    confirm = input(f"Are you sure you want to delete '{student.name}'? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        save_students(students)
        print("✅ Student deleted successfully.")
    else:
        print("Cancelled.")


# ---------------------- Menu / Driver ---------------------- #

def print_menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():
    students = load_students()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1-6.")


if __name__ == "__main__":
    main()