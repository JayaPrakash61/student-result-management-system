
import unittest
import tempfile
import sqlite3

from pathlib import Path
from unittest.mock import patch

import database.db_manager as db_manager

from services.student_service import (
    add_student,
    get_all_students,
    delete_student
)

from services.subject_service import (
    add_subject,
    get_all_subjects,
    delete_subject
)

from services.result_service import (
    add_marks,
    get_student_result,
    update_marks
)


class TestStudentResultSystem(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Create a separate temporary database for testing
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.test_db = Path(cls.temp_dir.name) / "test_database.db"

        cls.db_patcher = patch.object(
            db_manager, "DB_PATH", cls.test_db
        )
        cls.db_patcher.start()

        db_manager.create_tables()

    @classmethod
    def tearDownClass(cls):
        cls.db_patcher.stop()
        cls.temp_dir.cleanup()

    def setUp(self):
        # Clear test records before every test
        connection = db_manager.get_connection()

        try:
            connection.execute("DELETE FROM marks")
            connection.execute("DELETE FROM students")
            connection.execute("DELETE FROM subjects")
            connection.commit()
        finally:
            connection.close()

    # 1. Test student creation
    def test_add_student(self):
        student_id = add_student(
            "Arjun Kumar",
            "arjun@example.com",
            "9876543210"
        )

        students = get_all_students()

        self.assertTrue(student_id > 0)
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0]["name"], "Arjun Kumar")

    # 2. Test subject creation
    def test_add_subject(self):
        subject_id = add_subject("Python", 100)

        subjects = get_all_subjects()

        self.assertTrue(subject_id > 0)
        self.assertEqual(len(subjects), 1)
        self.assertEqual(subjects[0]["subject_name"], "Python")

    # 3. Test result calculation
    def test_calculate_student_result(self):
        student_id = add_student(
            "Arjun Kumar",
            "arjun@example.com"
        )

        math_id = add_subject("Mathematics", 100)
        python_id = add_subject("Python", 100)
        database_id = add_subject("Database", 100)

        add_marks(student_id, math_id, 85)
        add_marks(student_id, python_id, 92)
        add_marks(student_id, database_id, 78)

        result = get_student_result(student_id)

        self.assertEqual(result["total_obtained"], 255)
        self.assertEqual(result["total_maximum"], 300)
        self.assertEqual(result["percentage"], 85.0)
        self.assertEqual(result["grade"], "A")
        self.assertEqual(result["result"], "PASS")

    # 4. Test empty student name
    def test_empty_student_name(self):
        with self.assertRaises(ValueError):
            add_student("", "empty@example.com")

    # 5. Test invalid marks
    def test_invalid_marks(self):
        student_id = add_student(
            "Test Student",
            "invalidmarks@example.com"
        )

        subject_id = add_subject("Testing", 100)

        with self.assertRaises(ValueError):
            add_marks(student_id, subject_id, 150)

    # 6. Test duplicate student email
    def test_duplicate_student_email(self):
        add_student("Student One", "duplicate@example.com")

        with self.assertRaises(sqlite3.IntegrityError):
            add_student("Student Two", "duplicate@example.com")

    # 7. Test missing student
    def test_missing_student(self):
        with self.assertRaises(ValueError):
            get_student_result(99999)


if __name__ == "__main__":
    unittest.main()
