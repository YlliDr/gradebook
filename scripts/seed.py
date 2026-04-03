"""Seed script for gradebook sample data."""

from gradebook.service import add_course, add_grade, add_student, enroll


def main():
    """Create sample data."""
    student_1 = add_student("Ylli Dragusha")
    student_2 = add_student("Arta Berisha")
    student_3 = add_student("Luan Gashi")

    add_course("CS101", "Intro to CS")
    add_course("MATH201", "Discrete Mathematics")

    enroll(student_1, "CS101")
    enroll(student_1, "MATH201")
    enroll(student_2, "CS101")
    enroll(student_3, "MATH201")

    add_grade(student_1, "CS101", 95)
    add_grade(student_1, "CS101", 88)
    add_grade(student_1, "MATH201", 91)
    add_grade(student_2, "CS101", 78)
    add_grade(student_3, "MATH201", 85)

    print("Sample data created successfully.")


if __name__ == "__main__":
    main()