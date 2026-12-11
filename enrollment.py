class Enrollment:
    def __init__(self, enrollment_id, student_id, course_id, enroll_date):
        self.__enrollment_id = enrollment_id
        self.__student_id = student_id
        self.__course_id = course_id
        self.__enroll_date = enroll_date

    def get_enrollment_id(self):
        return self.__enrollment_id

    def get_student_id(self):
        return self.__student_id

    def get_course_id(self):
        return self.__course_id

    def get_enroll_date(self):
        return self.__enroll_date