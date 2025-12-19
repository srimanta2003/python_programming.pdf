import csv
import os
from typing import List, Optional
from .student import Student


class DatabaseError(Exception):
    pass


class Database:
    FIELDNAMES = ["roll", "name", "department", "marks"]

    def __init__(self, file_path: str = "students.csv"):
        self.file_path = file_path
        self._ensure_file()

    def _ensure_file(self):
        # Ensure CSV exists and has a header. If file is empty or missing header, write header.
        if not os.path.exists(self.file_path) or os.path.getsize(self.file_path) == 0:
            with open(self.file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
                writer.writeheader()
        else:
            # If file has content but header might be missing, check first line
            with open(self.file_path, "r", newline="", encoding="utf-8") as f:
                first = f.readline()
            if "roll" not in first:
                # Prepend header preserving existing content
                with open(self.file_path, "r+", newline="", encoding="utf-8") as f:
                    contents = f.read()
                    f.seek(0)
                    writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
                    writer.writeheader()
                    f.write(contents)

    def add_student(self, student: Student):
        if self.find_student(student.roll):
            raise DatabaseError(f"Student with roll {student.roll} already exists")
        with open(self.file_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writerow(student.to_dict())

    def get_all_students(self) -> List[Student]:
        students = []
        with open(self.file_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if any(row.values()):
                    students.append(Student.from_dict(row))
        return students

    def find_student(self, roll: str) -> Optional[Student]:
        with open(self.file_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get("roll") == roll:
                    return Student.from_dict(row)
        return None

    def update_student(self, roll: str, **kwargs):
        updated = False
        students = self.get_all_students()
        for i, s in enumerate(students):
            if s.roll == roll:
                # Update fields if present
                s.name = kwargs.get("name", s.name)
                s.department = kwargs.get("department", s.department)
                s.marks = float(kwargs.get("marks", s.marks))
                students[i] = s
                updated = True
                break
        if not updated:
            raise DatabaseError(f"Student with roll {roll} not found")
        # Write back all
        with open(self.file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for s in students:
                writer.writerow(s.to_dict())

    def delete_student(self, roll: str):
        students = self.get_all_students()
        new_students = [s for s in students if s.roll != roll]
        if len(new_students) == len(students):
            raise DatabaseError(f"Student with roll {roll} not found")
        with open(self.file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for s in new_students:
                writer.writerow(s.to_dict())
