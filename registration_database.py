import sqlite3

from student import Student
from course import Course


class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name='registration.db'):
        self.__conn = sqlite3.connect(db_name)
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    def __create_tables(self):
        # Create the Students table
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Students (
                StudentID INTEGER PRIMARY KEY,
                Name TEXT NOT NULL,
                Major TEXT NOT NULL
            )
        ''')

        # Create the Courses table
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Courses (
                CourseID INTEGER PRIMARY KEY,
                Title TEXT NOT NULL,
                Department TEXT NOT NULL,
                Credits INTEGER NOT NULL
            )
        ''')

        # Create the Enrollments table with foreign keys
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Enrollments (
                EnrollmentID INTEGER PRIMARY KEY,
                StudentID INTEGER NOT NULL,
                CourseID INTEGER NOT NULL,
                EnrollDate TEXT NOT NULL,
                FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
                FOREIGN KEY (CourseID) REFERENCES Courses(CourseID)
            )
        ''')
        self.__conn.commit()

    # ---------------- Students ----------------

    def add_student(self, student):
        self.__cur.execute(
            'INSERT INTO Students (StudentID, Name, Major) VALUES (?, ?, ?)',
            (student.get_student_id(), student.get_name(), student.get_major())
        )

    def update_student(self, student):
        self.__cur.execute(
            'UPDATE Students SET Name = ?, Major = ? WHERE StudentID = ?',
            (student.get_name(), student.get_major(), student.get_student_id())
        )

    def student_exists(self, student_id):
        self.__cur.execute(
            'SELECT COUNT(*) FROM Students WHERE StudentID = ?', (student_id,)
        )
        count = self.__cur.fetchone()[0]
        return count > 0

    def get_all_students(self):
        self.__cur.execute(
            'SELECT StudentID, Name, Major FROM Students ORDER BY StudentID'
        )
        rows = self.__cur.fetchall()
        students = []
        for row in rows:
            students.append(Student(row[0], row[1], row[2]))
        return students

    # ---------------- Courses ----------------

    def add_course(self, course):
        self.__cur.execute(
            'INSERT INTO Courses (CourseID, Title, Department, Credits) VALUES (?, ?, ?, ?)',
            (course.get_course_id(), course.get_title(),
             course.get_department(), course.get_credits())
        )

    def update_course(self, course):
        self.__cur.execute(
            'UPDATE Courses SET Title = ?, Department = ?, Credits = ? WHERE CourseID = ?',
            (course.get_title(), course.get_department(),
             course.get_credits(), course.get_course_id())
        )

    def course_exists(self, course_id):
        self.__cur.execute(
            'SELECT COUNT(*) FROM Courses WHERE CourseID = ?', (course_id,)
        )
        count = self.__cur.fetchone()[0]
        return count > 0

    def get_all_courses(self):
        self.__cur.execute(
            'SELECT CourseID, Title, Department, Credits FROM Courses ORDER BY CourseID'
        )
        rows = self.__cur.fetchall()
        courses = []
        for row in rows:
            courses.append(Course(row[0], row[1], row[2], row[3]))
        return courses

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment):
        self.__cur.execute(
            'INSERT INTO Enrollments (EnrollmentID, StudentID, CourseID, EnrollDate) '
            'VALUES (?, ?, ?, ?)',
            (enrollment.get_enrollment_id(), enrollment.get_student_id(),
             enrollment.get_course_id(), enrollment.get_enroll_date())
        )
        self.__conn.commit()

    def get_all_enrollments(self):
        # JOIN query: connects Enrollments to Students and Courses
        self.__cur.execute('''
            SELECT s.Name, c.Title
            FROM Enrollments e
            JOIN Students s ON e.StudentID = s.StudentID
            JOIN Courses c ON e.CourseID = c.CourseID
            ORDER BY e.EnrollmentID
        ''')
        return self.__cur.fetchall()

    def get_students_in_course(self, course_id):
        # First check if the course exists
        self.__cur.execute('SELECT Title FROM Courses WHERE CourseID = ?', (course_id,))
        course_row = self.__cur.fetchone()
        if course_row is None:
            return (None, [])
        title = course_row[0]

        self.__cur.execute('''
            SELECT s.Name
            FROM Enrollments e
            JOIN Students s ON e.StudentID = s.StudentID
            WHERE e.CourseID = ?
            ORDER BY s.Name
        ''', (course_id,))
        names = [row[0] for row in self.__cur.fetchall()]
        return (title, names)

    def get_courses_for_student(self, student_id):
        self.__cur.execute('SELECT Name FROM Students WHERE StudentID = ?', (student_id,))
        student_row = self.__cur.fetchone()
        if student_row is None:
            return (None, [])
        name = student_row[0]

        self.__cur.execute('''
            SELECT c.Title
            FROM Enrollments e
            JOIN Courses c ON e.CourseID = c.CourseID
            WHERE e.StudentID = ?
            ORDER BY c.Title
        ''', (student_id,))
        titles = [row[0] for row in self.__cur.fetchall()]
        return (name, titles)

    # ---------------- Transaction control ----------------

    def commit(self):
        self.__conn.commit()

    def rollback(self):
        self.__conn.rollback()

    def close(self):
        self.__conn.close()