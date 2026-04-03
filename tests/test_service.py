"""Unit tests for gradebook service."""

import os
import unittest

from gradebook.service import (
    add_course,
    add_grade,
    add_student,
    compute_average,
    enroll,
)


TEST_PATH = "data/test_gradebook.json"


class TestService(unittest.TestCase):
    """Tests for service functions."""

    def setUp(self):
        """Prepare a clean test file."""
        if os.path.exists(TEST_PATH):
            os.remove(TEST_PATH)

    def tearDown(self):
        """Remove test file after tests."""
        if os.path.exists(TEST_PATH):
            os.remove(TEST_PATH)

    def test_add_student(self):
        """Test that adding a student returns id 1 first."""
        student_id = add_student("Test Student", path=TEST_PATH)
        self.assertEqual(student_id, 1)

    def test_add_grade(self):
        """Test adding a grade to an enrollment."""
        student_id = add_student("Test Student", path=TEST_PATH)
        add_course("CS101", "Intro to CS", path=TEST_PATH)
        enroll(student_id, "CS101", path=TEST_PATH)
        add_grade(student_id, "CS101", 90, path=TEST_PATH)

        average = compute_average(student_id, "CS101", path=TEST_PATH)
        self.assertEqual(average, 90)

    def test_compute_average_happy_path(self):
        """Test average calculation with multiple grades."""
        student_id = add_student("Test Student", path=TEST_PATH)
        add_course("CS101", "Intro to CS", path=TEST_PATH)
        enroll(student_id, "CS101", path=TEST_PATH)
        add_grade(student_id, "CS101", 80, path=TEST_PATH)
        add_grade(student_id, "CS101", 100, path=TEST_PATH)

        average = compute_average(student_id, "CS101", path=TEST_PATH)
        self.assertEqual(average, 90)

    def test_compute_average_no_grades(self):
        """Test average calculation when there are no grades."""
        student_id = add_student("Test Student", path=TEST_PATH)
        add_course("CS101", "Intro to CS", path=TEST_PATH)
        enroll(student_id, "CS101", path=TEST_PATH)

        with self.assertRaises(ValueError):
            compute_average(student_id, "CS101", path=TEST_PATH)


if __name__ == "__main__":
    unittest.main()