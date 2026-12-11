import pickle

from student import Student
from course import Course


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        with open(file_path, 'rb') as f:
            data = pickle.load(f)

        inserted = 0
        updated = 0
        for row in data:
            student_id, name, major = row
            student = Student(student_id, name, major)
            if self.__db.student_exists(student_id):
                self.__db.update_student(student)
                updated += 1
            else:
                self.__db.add_student(student)
                inserted += 1

        self.__db.commit()
        return (inserted, updated)

    def load_courses(self, file_path):
        with open(file_path, 'rb') as f:
            data = pickle.load(f)

        inserted = 0
        updated = 0
        for row in data:
            course_id, title, department, credits = row
            course = Course(course_id, title, department, credits)
            if self.__db.course_exists(course_id):
                self.__db.update_course(course)
                updated += 1
            else:
                self.__db.add_course(course)
                inserted += 1

        self.__db.commit()
        return (inserted, updated)