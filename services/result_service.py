
from database.db_manager import get_connection


PASS_PERCENTAGE = 40


def add_marks(student_id, subject_id, marks_obtained):
    """Add marks for a student in a subject."""

    if isinstance(marks_obtained, bool) or not isinstance(marks_obtained, (int, float)):
        raise ValueError("Marks must be a number.")

    connection = get_connection()

    try:
        subject = connection.execute(
            "SELECT max_marks FROM subjects WHERE subject_id = ?",
            (subject_id,)
        ).fetchone()

        if not subject:
            raise ValueError("Subject not found.")

        if not connection.execute(
            "SELECT 1 FROM students WHERE student_id = ?",
            (student_id,)
        ).fetchone():
            raise ValueError("Student not found.")

        if not 0 <= marks_obtained <= subject["max_marks"]:
            raise ValueError(
                f"Marks must be between 0 and {subject['max_marks']}."
            )

        cursor = connection.execute(
            """
            INSERT INTO marks (student_id, subject_id, marks_obtained)
            VALUES (?, ?, ?)
            """,
            (student_id, subject_id, marks_obtained)
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def update_marks(student_id, subject_id, marks_obtained):
    """Update existing marks for a student."""

    if isinstance(marks_obtained, bool) or not isinstance(marks_obtained, (int, float)):
        raise ValueError("Marks must be a number.")

    connection = get_connection()

    try:
        subject = connection.execute(
            "SELECT max_marks FROM subjects WHERE subject_id = ?",
            (subject_id,)
        ).fetchone()

        if not subject:
            raise ValueError("Subject not found.")

        if not 0 <= marks_obtained <= subject["max_marks"]:
            raise ValueError(
                f"Marks must be between 0 and {subject['max_marks']}."
            )

        cursor = connection.execute(
            """
            UPDATE marks
            SET marks_obtained = ?
            WHERE student_id = ? AND subject_id = ?
            """,
            (marks_obtained, student_id, subject_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_student_result(student_id):
    """Calculate a student's complete academic result."""

    connection = get_connection()

    try:
        student = connection.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        ).fetchone()

        if not student:
            raise ValueError("Student not found.")

        records = connection.execute(
            """
            SELECT
                s.subject_name,
                s.max_marks,
                m.marks_obtained
            FROM marks m
            JOIN subjects s
                ON m.subject_id = s.subject_id
            WHERE m.student_id = ?
            ORDER BY s.subject_name
            """,
            (student_id,)
        ).fetchall()

        if not records:
            raise ValueError("No marks have been entered for this student.")

        total_obtained = sum(row["marks_obtained"] for row in records)
        total_maximum = sum(row["max_marks"] for row in records)

        percentage = (total_obtained / total_maximum) * 100

        # Student must score at least 40% in every subject.
        passed = all(
            row["marks_obtained"] >= row["max_marks"] * PASS_PERCENTAGE / 100
            for row in records
        )

        if not passed:
            grade = "F"
        elif percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "E"

        subject_results = []

        for row in records:
            subject_results.append({
                "subject": row["subject_name"],
                "marks_obtained": row["marks_obtained"],
                "max_marks": row["max_marks"],
                "percentage": round(
                    row["marks_obtained"] / row["max_marks"] * 100, 2
                ),
                "status": (
                    "PASS"
                    if row["marks_obtained"] >= row["max_marks"] * 0.40
                    else "FAIL"
                )
            })

        return {
            "student_id": student["student_id"],
            "student_name": student["name"],
            "subjects": subject_results,
            "total_obtained": total_obtained,
            "total_maximum": total_maximum,
            "percentage": round(percentage, 2),
            "grade": grade,
            "result": "PASS" if passed else "FAIL"
        }

    finally:
        connection.close()
