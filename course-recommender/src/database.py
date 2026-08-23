"""
Database module for persisting student submissions.
Uses SQLite — no separate server needed.
"""
import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "data", "submissions.db"
)


def get_connection() -> sqlite3.Connection:
    """Return a connection (creates DB + tables on first call)."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp       TEXT    NOT NULL,
            student_name    TEXT,
            scores          TEXT    NOT NULL,
            recommendations TEXT    NOT NULL,
            eligible_courses TEXT   NOT NULL
        )
    """)
    conn.commit()
    return conn


def save_submission(
    student_name: str,
    scores: dict,
    recommendations: list,
    eligible_courses: list,
):
    """Persist one student submission."""
    conn = get_connection()
    conn.execute(
        "INSERT INTO submissions "
        "(timestamp, student_name, scores, recommendations, eligible_courses) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            datetime.now().isoformat(),
            student_name or "Anonymous",
            json.dumps(scores),
            json.dumps(recommendations),
            json.dumps(eligible_courses),
        ),
    )
    conn.commit()
    conn.close()


def get_all_submissions() -> list:
    """Retrieve all past submissions, newest first."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM submissions ORDER BY timestamp DESC"
    ).fetchall()
    conn.close()
    return rows


def get_submission_count() -> int:
    """Return total number of submissions."""
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM submissions").fetchone()[0]
    conn.close()
    return count
