import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'data/students.dat'
COURSES_FILE = 'data/courses.dat'


def main():
    # Create the RegistrationDatabase and DataLoader objects
    db = RegistrationDatabase(DATABASE_NAME)
    loader = DataLoader(db)

    # Load courses and students data from files to the tables
    print("Loading data files...")
    load_courses(loader, db)
    load_students(loader, db)

    # Menu loop
    while True:
        display_menu()
        choice = input("Enter choice: ").strip()

        if choice == '1':
            view_all_students(db)
        elif choice == '2':
            view_all_courses(db)
        elif choice == '3':
            view_all_enrollments(db)
        elif choice == '4':
            enroll_student(db)
        elif choice == '5':
            view_students_in_course(db)
        elif choice == '6':
            view_courses_for_student(db)
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

    db.close()


def display_menu():
    print("\n===== College Registration System =====")
    print("1. View all students")
    print("2. View all courses")
    print("3. View all enrollments")
    print("4. Enroll a student in a course")
    print("5. View students in a course")
    print("6. View courses for a student")
    print("7. Exit")


def read_int(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        return None


def load_students(loader, db):
    try:
        inserted, updated = loader.load_students(STUDENTS_FILE)
        print(f"Students loaded: {inserted} added, {updated} updated.")
    except FileNotFoundError:
        print(f"Error: {STUDENTS_FILE} not found.")
        db.rollback()
    except (pickle.UnpicklingError, EOFError):
        print("Error: could not read students data file.")
        db.rollback()
    except sqlite3.Error as e:
        print(f"Database error loading students: {e}")
        db.rollback()


def load_courses(loader, db):
    try:
        inserted, updated = loader.load_courses(COURSES_FILE)
        print(f"Courses loaded: {inserted} added, {updated} updated.")
    except FileNotFoundError:
        print(f"Error: {COURSES_FILE} not found.")
        db.rollback()
    except (pickle.UnpicklingError, EOFError):
        print("Error: could not read courses data file.")
        db.rollback()
    except sqlite3.Error as e:
        print(f"Database error loading courses: {e}")
        db.rollback()


def enroll_student(db):
    # Show current students and courses
    view_all_students(db)
    view_all_courses(db)

    student_id = read_int("Enter Student ID to enroll: ")
    if student_id is None:
        print("Invalid Student ID.")
        return

    course_id = read_int("Enter Course ID: ")
    if course_id is None:
        print("Invalid Course ID.")
        return

    # Verify both exist
    if not db.student_exists(student_id):
        print(f"Student ID {student_id} does not exist.")
        return
    if not db.course_exists(course_id):
        print(f"Course ID {course_id} does not exist.")
        return

    # Create enrollment; use current date
    today = datetime.date.today().isoformat()
    # Simple ID scheme: count existing + 1 (amateur approach)
    enrollment_id = int(datetime.datetime.now().timestamp())

    enrollment = Enrollment(enrollment_id, student_id, course_id, today)

    try:
        db.add_enrollment(enrollment)
        print("Enrollment successful!")
    except sqlite3.IntegrityError:
        print("Error: duplicate enrollment (already enrolled).")
        db.rollback()
    except sqlite3.Error as e:
        print(f"Database error during enrollment: {e}")
        db.rollback()


def view_all_students(db):
    print("\n--- Students ---")
    students = db.get_all_students()
    if not students:
        print("(no students)")
    for s in students:
        print(s)


def view_all_courses(db):
    print("\n--- Courses ---")
    courses = db.get_all_courses()
    if not courses:
        print("(no courses)")
    for c in courses:
        print(c)


def view_all_enrollments(db):
    print("\n--- Enrollments ---")
    rows = db.get_all_enrollments()
    if not rows:
        print("(no enrollments)")
    for name, title in rows:
        print(f"Student: {name}   Course: {title}")


def view_students_in_course(db):
    view_all_courses(db)
    course_id = read_int("Enter Course ID: ")
    if course_id is None:
        print("Invalid Course ID.")
        return

    title, names = db.get_students_in_course(course_id)
    if title is None:
        print(f"Course ID {course_id} does not exist.")
        return

    print(f"\nStudents enrolled in {title}:")
    if not names:
        print("(no students)")
    for n in names:
        print(f"  - {n}")


def view_courses_for_student(db):
    view_all_students(db)
    student_id = read_int("Enter Student ID: ")
    if student_id is None:
        print("Invalid Student ID.")
        return

    name, titles = db.get_courses_for_student(student_id)
    if name is None:
        print(f"Student ID {student_id} does not exist.")
        return

    print(f"\nCourses for {name}:")
    if not titles:
        print("(no courses)")
    for t in titles:
        print(f"  - {t}")


# Execute the main function.
if __name__ == '__main__':
    main()