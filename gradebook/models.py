"""Data models for the gradebook application."""


class Student:
    """Represent a student"""

    def __init__(self, student_id, name):
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("Student id must be a positive integer.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty.")

        self.id = student_id
        self.name = name.strip()

    def __str__(self):
        return f"Student(id={self.id}, name='{self.name}')"


class Course:
    """Represents a course"""

    def __init__(self, code, title):
        if not isinstance(code, str) or not code.strip():
            raise ValueError("Course code cannot be empty.")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title cannot be empty.")

        self.code = code.strip()
        self.title = title.strip()

    def __str__(self):
        return f"Course(code='{self.code}', title='{self.title}')"


class Enrollment:
    """Represents a student enrollment in a course."""

    def __init__(self, student_id, course_code, grades=None):
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("Student id must be a positive integer.")
        if not isinstance(course_code, str) or not course_code.strip():
            raise ValueError("Course code cannot be empty.")

        if grades is None:
            grades = []

        if not isinstance(grades, list):
            raise ValueError("Grades must be a list.")

        for grade in grades:
            if not isinstance(grade, (int, float)) or grade < 0 or grade > 100:
                raise ValueError("Grades must be numeric values between 0 and 100.")

        self.student_id = student_id
        self.course_code = course_code.strip()
        self.grades = grades

    def __str__(self):
        return (
            f"Enrollment(student_id={self.student_id}, "
            f"course_code='{self.course_code}', grades={self.grades})"
        )