import sqlite3
from pathlib import Path
from typing import Iterable

from .config import DB_PATH, DATA_DIR
from .models import Student

CREATE_STUDENTS_TABLE = """
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    score REAL NOT NULL,
    rank INTEGER,
    source_data TEXT
);
"""


def ensure_database() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(CREATE_STUDENTS_TABLE)
        conn.commit()


def save_students(students: Iterable[Student]) -> None:
    ensure_database()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(CREATE_STUDENTS_TABLE)
        conn.executemany(
            "INSERT OR REPLACE INTO students (student_id, name, score, rank, source_data) VALUES (?, ?, ?, ?, ?)",
            [
                (
                    student.student_id,
                    student.name,
                    student.score,
                    student.rank,
                    str(student.source_data),
                )
                for student in students
            ],
        )
        conn.commit()


def get_merit_list(limit: int | None = None) -> list[Student]:
    ensure_database()
    query = "SELECT student_id, name, score, rank, source_data FROM students ORDER BY rank ASC, score DESC"
    if limit is not None:
        query += " LIMIT ?"
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(query, (limit,) if limit is not None else ())
        return [Student.from_row(row) for row in cursor.fetchall()]
