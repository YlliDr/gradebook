"""Utility functions for validation."""


def parse_grade(value):
    """Convert a value to a valid grade between 0 and 100."""
    try:
        grade = float(value)
    except (TypeError, ValueError):
        raise ValueError("Grade must be a number.")

    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")

    return grade