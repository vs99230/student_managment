"""
app.py
------
Flask web server for the Student Management System.
Reuses the same Student class (student.py) and students.json data file
that the CLI (main.py) uses, so both interfaces stay in sync.
"""

import json
import os
from flask import Flask, render_template, request, jsonify

from student import Student

app = Flask(__name__)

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


# ---------------------- Page Route ---------------------- #

@app.route("/")
def index():
    return render_template("index.html")


# ---------------------- API Routes ---------------------- #

@app.route("/api/students", methods=["GET"])
def api_get_students():
    """Return all students, optionally filtered by a search query (?q=)."""
    students = load_students()
    query = request.args.get("q", "").strip().lower()

    if query:
        students = [
            s for s in students
            if query == s.roll_no.lower() or query in s.name.lower()
        ]

    return jsonify([s.to_dict() for s in students])


@app.route("/api/students", methods=["POST"])
def api_add_student():
    """Add a new student. Expects JSON: {roll_no, name, age, marks}."""
    data = request.get_json(force=True, silent=True) or {}

    roll_no = str(data.get("roll_no", "")).strip()
    name = str(data.get("name", "")).strip()
    age = data.get("age")
    marks = data.get("marks")

    if not roll_no or not name:
        return jsonify({"error": "Roll No and Name are required."}), 400

    try:
        age = int(age)
    except (TypeError, ValueError):
        return jsonify({"error": "Age must be a valid number."}), 400

    try:
        marks = float(marks)
    except (TypeError, ValueError):
        return jsonify({"error": "Marks must be a valid number."}), 400

    students = load_students()

    if any(s.roll_no == roll_no for s in students):
        return jsonify({"error": f"A student with Roll No '{roll_no}' already exists."}), 409

    student = Student(roll_no, name, age, marks)
    students.append(student)
    save_students(students)

    return jsonify(student.to_dict()), 201


@app.route("/api/students/<roll_no>", methods=["PUT"])
def api_update_student(roll_no):
    """Update an existing student by roll number. Expects JSON with any of: name, age, marks."""
    students = load_students()
    student = next((s for s in students if s.roll_no == roll_no), None)

    if not student:
        return jsonify({"error": "Student not found."}), 404

    data = request.get_json(force=True, silent=True) or {}

    if "name" in data and str(data["name"]).strip():
        student.name = str(data["name"]).strip()

    if "age" in data and str(data["age"]).strip() != "":
        try:
            student.age = int(data["age"])
        except (TypeError, ValueError):
            return jsonify({"error": "Age must be a valid number."}), 400

    if "marks" in data and str(data["marks"]).strip() != "":
        try:
            student.marks = float(data["marks"])
        except (TypeError, ValueError):
            return jsonify({"error": "Marks must be a valid number."}), 400

    save_students(students)
    return jsonify(student.to_dict())


@app.route("/api/students/<roll_no>", methods=["DELETE"])
def api_delete_student(roll_no):
    """Delete a student by roll number."""
    students = load_students()
    student = next((s for s in students if s.roll_no == roll_no), None)

    if not student:
        return jsonify({"error": "Student not found."}), 404

    students.remove(student)
    save_students(students)
    return jsonify({"message": f"Student '{student.name}' deleted successfully."})


if __name__ == "__main__":
    app.run(debug=True)