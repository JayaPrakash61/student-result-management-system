
from database.db_manager import get_connection


def add_subject(subject_name, max_marks=100):

    subject_name = subject_name.strip()

    if not subject_name:
        raise ValueError("Subject name cannot be empty.")

    if isinstance(max_marks, bool) or not isinstance(max_marks, int) or max_marks <= 0:
        raise ValueError("Maximum marks must be a positive integer.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO subjects (subject_name, max_marks)
            VALUES (?, ?)
            """,
            (subject_name, max_marks)
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_subjects():

    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM subjects ORDER BY subject_id"
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def delete_subject(subject_id):

    connection = get_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM subjects WHERE subject_id = ?",
            (subject_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
