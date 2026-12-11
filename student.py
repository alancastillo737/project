class Student:
    def __init__(self, student_id, name, major):
        self.__student_id = student_id
        self.__name = name
        self.__major = major

    def get_student_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_major(self):
        return self.__major

    def __str__(self):
        return f"{self.__student_id} - {self.__name} ({self.__major})"