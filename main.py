"""Command-line interface for the gradebook application."""

import argparse
import logging
import os

from gradebook.service import (
    add_course,
    add_grade,
    add_student,
    compute_average,
    compute_gpa,
    enroll,
    list_courses,
    list_enrollments,
    list_students,
)

LOG_PATH = "logs/app.log"


def setup_logging():
    """Configure application logging."""
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def main():
    """Run the CLI."""
    setup_logging()

    parser = argparse.ArgumentParser(description="Gradebook CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_student_parser = subparsers.add_parser("add-student", help="Add a student")
    add_student_parser.add_argument("--name", required=True, help="Student name")

    add_course_parser = subparsers.add_parser("add-course", help="Add a course")
    add_course_parser.add_argument("--code", required=True, help="Course code")
    add_course_parser.add_argument("--title", required=True, help="Course title")

    enroll_parser = subparsers.add_parser("enroll", help="Enroll a student in a course")
    enroll_parser.add_argument("--student-id", required=True, type=int, help="Student ID")
    enroll_parser.add_argument("--course", required=True, help="Course code")

    add_grade_parser = subparsers.add_parser("add-grade", help="Add a grade")
    add_grade_parser.add_argument("--student-id", required=True, type=int, help="Student ID")
    add_grade_parser.add_argument("--course", required=True, help="Course code")
    add_grade_parser.add_argument("--grade", required=True, help="Grade value")

    list_parser = subparsers.add_parser("list", help="List stored data")
    list_parser.add_argument("entity", choices=["students", "courses", "enrollments"])
    list_parser.add_argument("--sort", help="Sort field")

    avg_parser = subparsers.add_parser("avg", help="Compute course average")
    avg_parser.add_argument("--student-id", required=True, type=int, help="Student ID")
    avg_parser.add_argument("--course", required=True, help="Course code")

    gpa_parser = subparsers.add_parser("gpa", help="Compute student GPA")
    gpa_parser.add_argument("--student-id", required=True, type=int, help="Student ID")

    args = parser.parse_args()

    try:
        if args.command == "add-student":
            student_id = add_student(args.name)
            print(f"Student added successfully with id {student_id}.")

        elif args.command == "add-course":
            add_course(args.code, args.title)
            print(f"Course {args.code} added successfully.")

        elif args.command == "enroll":
            enroll(args.student_id, args.course)
            print(
                f"Student {args.student_id} enrolled successfully in course {args.course}."
            )

        elif args.command == "add-grade":
            add_grade(args.student_id, args.course, args.grade)
            print(
                f"Grade added successfully for student {args.student_id} in {args.course}."
            )

        elif args.command == "list":
            if args.entity == "students":
                sort_by = args.sort if args.sort else "name"
                students = list_students(sort_by=sort_by)
                for student in students:
                    print(f"ID: {student['id']} | Name: {student['name']}")

            elif args.entity == "courses":
                sort_by = args.sort if args.sort else "code"
                courses = list_courses(sort_by=sort_by)
                for course in courses:
                    print(f"Code: {course['code']} | Title: {course['title']}")

            elif args.entity == "enrollments":
                enrollments = list_enrollments()
                for enrollment_item in enrollments:
                    print(
                        f"Student ID: {enrollment_item['student_id']} | "
                        f"Course: {enrollment_item['course_code']} | "
                        f"Grades: {enrollment_item['grades']}"
                    )

        elif args.command == "avg":
            average = compute_average(args.student_id, args.course)
            print(
                f"Average for student {args.student_id} in {args.course}: {average:.2f}"
            )

        elif args.command == "gpa":
            gpa = compute_gpa(args.student_id)
            print(f"GPA for student {args.student_id}: {gpa:.2f}")

        else:
            parser.print_help()

    except ValueError as error:
        logging.error("Validation error: %s", error)
        print(f"Error: {error}")
    except Exception as error:
        logging.error("Unexpected error: %s", error)
        print("An unexpected error occurred.")


if __name__ == "__main__":
    main()