"""Business logic for the gradebook application."""

from .storage import load_data, save_data
from .utils import parse_grade


def _find_student(data, student_id):
    """Find a student by id."""
    for student in data["students"]:
        if student["id"] == student_id:
            return student
    return None


def _find_course(data, course_code):
    """Find a course by code."""
    for course in data["courses"]:
        if course["code"] == course_code:
            return course
    return None


def _find_enrollment(data, student_id, course_code):
    """Find an enrollment by student id and course code."""
    for enrollment in data["enrollments"]:
        if (
            enrollment["student_id"] == student_id
            and enrollment["course_code"] == course_code
        ):
            return enrollment
    return None


def add_student(name, path="data/gradebook.json"):
    """Add a student and return the new student id."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name cannot be empty.")

    data = load_data(path)

    next_id = 1
    if data["students"]:
        next_id = max(student["id"] for student in data["students"]) + 1

    new_student = {
        "id": next_id,
        "name": name.strip()
    }

    data["students"].append(new_student)
    save_data(data, path)
    return next_id


def add_course(code, title, path="data/gradebook.json"):
    """Add a course."""
    if not isinstance(code, str) or not code.strip():
        raise ValueError("Course code cannot be empty.")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Course title cannot be empty.")

    data = load_data(path)

    if _find_course(data, code.strip()):
        raise ValueError("Course already exists.")

    new_course = {
        "code": code.strip(),
        "title": title.strip()
    }

    data["courses"].append(new_course)
    save_data(data, path)


def enroll(student_id, course_code, path="data/gradebook.json"):
    """Enroll a student in a course."""
    data = load_data(path)

    if not _find_student(data, student_id):
        raise ValueError("Student not found.")

    if not _find_course(data, course_code):
        raise ValueError("Course not found.")

    if _find_enrollment(data, student_id, course_code):
        raise ValueError("Student is already enrolled in this course.")

    new_enrollment = {
        "student_id": student_id,
        "course_code": course_code,
        "grades": []
    }

    data["enrollments"].append(new_enrollment)
    save_data(data, path)


def add_grade(student_id, course_code, grade, path="data/gradebook.json"):
    """Add a grade to a student's enrollment."""
    data = load_data(path)

    enrollment = _find_enrollment(data, student_id, course_code)
    if not enrollment:
        raise ValueError("Enrollment not found.")

    valid_grade = parse_grade(grade)
    enrollment["grades"].append(valid_grade)
    save_data(data, path)


def list_students(path="data/gradebook.json", sort_by="name"):
    """Return all students sorted by id or name."""
    data = load_data(path)

    if sort_by == "id":
        return sorted(data["students"], key=lambda student: student["id"])

    return sorted(data["students"], key=lambda student: student["name"].lower())


def list_courses(path="data/gradebook.json", sort_by="code"):
    """Return all courses sorted by code or title."""
    data = load_data(path)

    if sort_by == "title":
        return sorted(data["courses"], key=lambda course: course["title"].lower())

    return sorted(data["courses"], key=lambda course: course["code"].lower())


def list_enrollments(path="data/gradebook.json"):
    """Return all enrollments sorted by student id and course code."""
    data = load_data(path)

    return sorted(
        data["enrollments"],
        key=lambda enrollment: (enrollment["student_id"], enrollment["course_code"])
    )


def compute_average(student_id, course_code, path="data/gradebook.json"):
    """Compute the average grade for one student in one course."""
    data = load_data(path)

    enrollment = _find_enrollment(data, student_id, course_code)
    if not enrollment:
        raise ValueError("Enrollment not found.")

    if not enrollment["grades"]:
        raise ValueError("No grades available for this enrollment.")

    return sum(enrollment["grades"]) / len(enrollment["grades"])


def compute_gpa(student_id, path="data/gradebook.json"):
    """Compute GPA as the mean of course averages for a student."""
    data = load_data(path)

    if not _find_student(data, student_id):
        raise ValueError("Student not found.")

    student_enrollments = [
        enrollment for enrollment in data["enrollments"]
        if enrollment["student_id"] == student_id and enrollment["grades"]
    ]

    if not student_enrollments:
        raise ValueError("This student has no graded enrollments.")

    course_averages = [
        sum(enrollment["grades"]) / len(enrollment["grades"])
        for enrollment in student_enrollments
    ]

    return sum(course_averages) / len(course_averages)