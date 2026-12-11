class Course:
    def __init__(self, course_id, title, department, credits):
        self.__course_id = course_id
        self.__title = title
        self.__department = department
        self.__credits = credits

    def get_course_id(self):
        return self.__course_id

    def get_title(self):
        return self.__title

    def get_department(self):
        return self.__department

    def get_credits(self):
        return self.__credits

    def __str__(self):
        return f"{self.__course_id} - {self.__title} ({self.__department}, {self.__credits} credits)"