"""CLI for Student Management System"""
from student_management.student import Student
from student_management.database import Database, DatabaseError


def print_menu():
    print("\nStudent Management System")
    print("1. Add new student")
    print("2. Display all students")
    print("3. Search student by roll")
    print("4. Update student information")
    print("5. Delete student record")
    print("6. Exit")


def input_student() -> Student:
    roll = input("Enter roll number: ").strip()
    name = input("Enter name: ").strip()
    department = input("Enter department: ").strip()
    while True:
        try:
            marks = float(input("Enter marks (e.g., 78.5): ").strip())
            break
        except ValueError:
            print("Invalid marks. Enter a numeric value.")
    return Student(roll=roll, name=name, department=department, marks=marks)


def main_loop(db: Database):
    while True:
        print_menu()
        choice = input("Choose an option [1-6]: ").strip()
        if choice == "1":
            try:
                s = input_student()
                db.add_student(s)
                print("Student added successfully ✅")
            except DatabaseError as e:
                print("Error:", e)
        elif choice == "2":
            students = db.get_all_students()
            if not students:
                print("No students found.")
            else:
                print("\nAll Students:")
                for s in students:
                    print(f"Roll: {s.roll}, Name: {s.name}, Dept: {s.department}, Marks: {s.marks}")
        elif choice == "3":
            roll = input("Enter roll to search: ").strip()
            s = db.find_student(roll)
            if s:
                print(f"Found: Roll: {s.roll}, Name: {s.name}, Dept: {s.department}, Marks: {s.marks}")
            else:
                print("Student not found.")
        elif choice == "4":
            roll = input("Enter roll to update: ").strip()
            try:
                existing = db.find_student(roll)
                if not existing:
                    print("Student not found.")
                    continue
                print("Press Enter to keep current value.")
                name = input(f"Name [{existing.name}]: ").strip() or existing.name
                department = input(f"Department [{existing.department}]: ").strip() or existing.department
                marks_input = input(f"Marks [{existing.marks}]: ").strip()
                marks = existing.marks
                if marks_input:
                    marks = float(marks_input)
                db.update_student(roll, name=name, department=department, marks=marks)
                print("Student updated successfully ✅")
            except (DatabaseError, ValueError) as e:
                print("Error:", e)
        elif choice == "5":
            roll = input("Enter roll to delete: ").strip()
            try:
                db.delete_student(roll)
                print("Student deleted successfully ✅")
            except DatabaseError as e:
                print("Error:", e)
        elif choice == "6":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    db = Database()
    try:
        main_loop(db)
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting.")
