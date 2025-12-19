# Student Management System (CLI)

A small, menu-driven Student Management System implemented in Python using OOP and CSV-based persistent storage. Suitable for a college project submission.

## Features ✅
- Add new student details (Roll Number, Name, Department, Marks)
- Display all student records
- Search student by Roll Number
- Update student information
- Delete student record
- Persistent storage using `students.csv`
- Input validation and exception handling

## Project Structure 🔧
```
student_management/
│── main.py         # CLI menu and user interactions
│── student.py      # Student dataclass (+ helpers)
│── database.py     # Database class wrapping CSV operations
│── students.csv    # Data storage (created automatically)
│── README.md       # This document
tests/
│── test_student_management.py
```

## Technical details 💡
- Python 3
- `Student` is implemented as a `dataclass` with a `to_dict`/`from_dict` helper
- `Database` encapsulates CSV interactions and exposes CRUD methods
- Robustness:
  - Prevents duplicate roll numbers
  - Validates numeric marks input
  - Handles missing or empty CSV files (adds header automatically)
  - Raises `DatabaseError` on invalid operations

## How to run ▶️
1. Clone or copy the project files into a folder
2. From the project root run:

    PYTHONPATH=$(pwd) python -m student_management.main

3. Use the menu to interact with the system.

## Running tests 🧪
Install `pytest` if you don't have it, then run:

    PYTHONPATH=$(pwd) pytest tests -q

## Viva / Project Explanation Notes 🎓
- Explain the separation of concerns: `Student` (data), `Database` (persistence), `main` (UI)
- Discuss why CSV is fine for a basic project and highlight limitations (concurrency, scalability)
- Demonstrate a sample scenario: add student → display all → update → delete
- Talk about unit testing (`pytest`) and how database uses temporary files for tests

## Future enhancements 🚀
- Replace CSV with SQLite for transactional safety and queries
- Add subject-wise marks (store as JSON or separate table)
- Add import/export (JSON/Excel)
- Add role-based authentication and logging
- Build a web or GUI front end

---

If you want, I can also add a `requirements.txt` or small Makefile to automate tests and linting.