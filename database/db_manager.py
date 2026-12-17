
import sqlite3
from pathlib import Path

# Store the database in the project root
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "student_results.db"


def get_connection():
    """Create and return a database connection."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection



def create_tables():
    connection = get_connection()
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                phone TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_name TEXT NOT NULL UNIQUE,
                max_marks INTEGER NOT NULL DEFAULT 100
                    CHECK(max_marks > 0)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS marks (
                mark_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject_id INTEGER NOT NULL,
                marks_obtained REAL NOT NULL,
                FOREIGN KEY(student_id)
                    REFERENCES students(student_id)
                    ON DELETE CASCADE,
                FOREIGN KEY(subject_id)
                    REFERENCES subjects(subject_id)
                    ON DELETE CASCADE,
                UNIQUE(student_id, subject_id)
            )
        """)

        connection.commit()
        print("Database tables created successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
