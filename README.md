# Student Management System

A **Student Management System** built in pure Python — usable both as a **command-line app** and as a **Flask web app**, sharing the same OOP logic (`student.py`) and data file (`students.json`).

## 📁 Folder Structure

```
student-management-system/
│
├── app.py              # Flask server (web UI + REST API)
├── main.py             # Existing CLI (terminal menu)
├── student.py           # Existing OOP logic - Student class
├── students.json         # Shared JSON data storage
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web UI (ledger/register style)
└── README.md
```

## ✨ Features

- ➕ Add a new student (Roll No, Name, Age, Marks)
- 📋 View all students
- 🔍 Search by Roll No or Name
- ✏️ Update an existing student
- 🗑️ Delete a student record
- 💾 Persistent storage in `students.json`
- 🖥️ **Two interfaces, one data file:** CLI (`main.py`) and web app (`app.py`) both read/write the same `students.json`, so records added from one are visible in the other.

## ▶️ How to Run

### 1. Install dependencies (only needed for the web app)

```bash
cd student-management-system
pip install -r requirements.txt
```

### 2A. Run the CLI

```bash
python main.py
```

Terminal menu:
```
===== Student Management System =====
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
```

### 2B. Run the Web App

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## 🌐 Web App — API Endpoints

| Method | Endpoint                  | Description                          |
|--------|----------------------------|---------------------------------------|
| GET    | `/api/students`            | Get all students (supports `?q=` search) |
| POST   | `/api/students`            | Add a new student                     |
| PUT    | `/api/students/<roll_no>`  | Update an existing student            |
| DELETE | `/api/students/<roll_no>`  | Delete a student                      |

## 🖼️ Web UI

A clean "register book" style interface — search bar, sortable table with roll-number tags, and a modal form for adding/editing entries. Fully responsive down to mobile.

## 📌 Notes

- Roll numbers must be unique — duplicate entries are blocked (both CLI and API).
- All validation (age/marks must be numbers, required fields) is enforced in both interfaces.
- No database required — data lives in `students.json` as a simple JSON array.

## 🛠️ Tech Used

- Python 3 (Standard Library)
- Flask (web server + REST API)
- HTML / CSS / vanilla JavaScript (no frontend framework)
- JSON for data storage