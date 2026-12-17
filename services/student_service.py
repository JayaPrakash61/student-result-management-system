
from database.db_manager import get_connection
import re


def validate_name(name):
    if not name or not name.strip():
        raise ValueError("Student name cannot be empty.")


def add_student(name, email=None, phone=None):
    """Register a new student."""

    validate_name(name)

    name = name.strip()
    email = email.strip() if email and email.strip() else None
    phone = phone.strip() if phone and phone.strip() else None

    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Please enter a valid email address.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO students (name, email, phone)
            VALUES (?, ?, ?)
            """,
            (name, email, phone)
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_students():
    """Retrieve all registered students."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM students ORDER BY student_id"
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_student_by_id(student_id):
    """Retrieve a student using their ID."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        )

        row = cursor.fetchone()
        return dict(row) if row else None

    finally:
        connection.close()


def search_students(keyword):
    """Search students by name or email."""

    keyword = keyword.strip()

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT * FROM students
            WHERE name LIKE ? OR email LIKE ?
            ORDER BY name
            """,
            (f"%{keyword}%", f"%{keyword}%")
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def update_student(student_id, name, email=None, phone=None):
    """Update student information."""

    validate_name(name)

    name = name.strip()
    email = email.strip() if email and email.strip() else None
    phone = phone.strip() if phone and phone.strip() else None

    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Please enter a valid email address.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE students
            SET name = ?, email = ?, phone = ?
            WHERE student_id = ?
            """,
            (name, email, phone, student_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_student(student_id):
    """Delete a student and associated marks."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
