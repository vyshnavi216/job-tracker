"""
SQLite storage for job analyses and longitudinal gap tracking.
"""

import json
import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "tracker.db")


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id               INTEGER PRIMARY KEY AUTOINCREMENT,
                company          TEXT    NOT NULL DEFAULT 'Unknown',
                role             TEXT    NOT NULL DEFAULT 'Unknown',
                date             TEXT    NOT NULL,
                jd_snippet       TEXT,
                matched_skills   TEXT,   -- JSON array
                missing_skills   TEXT,   -- JSON array
                bonus_skills     TEXT,   -- JSON array
                match_percentage INTEGER
            )
        """)
        conn.commit()


def save_analysis(company: str, role: str, jd_text: str, gap: dict) -> int:
    with _connect() as conn:
        cur = conn.execute(
            """INSERT INTO analyses
               (company, role, date, jd_snippet, matched_skills, missing_skills, bonus_skills, match_percentage)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                company,
                role,
                datetime.now().isoformat(timespec="seconds"),
                jd_text[:600],
                json.dumps(gap["matched"]),
                json.dumps(gap["missing"]),
                json.dumps(gap["bonus"]),
                gap["match_percentage"],
            ),
        )
        conn.commit()
        return cur.lastrowid


def get_history() -> list:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM analyses ORDER BY date DESC"
        ).fetchall()

    result = []
    for row in rows:
        d = dict(row)
        d["matched_skills"] = json.loads(d["matched_skills"] or "[]")
        d["missing_skills"] = json.loads(d["missing_skills"] or "[]")
        d["bonus_skills"]   = json.loads(d["bonus_skills"]   or "[]")
        result.append(d)
    return result


def get_recurring_gaps(top_n: int = 15) -> list:
    """Return skills most frequently missing across all stored analyses."""
    history = get_history()
    if not history:
        return []

    counts: dict[str, int] = {}
    for entry in history:
        for skill in entry["missing_skills"]:
            counts[skill] = counts.get(skill, 0) + 1

    total = len(history)
    sorted_gaps = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    return [
        {
            "skill": skill,
            "count": count,
            "percentage": round(count / total * 100),
        }
        for skill, count in sorted_gaps[:top_n]
    ]


def delete_analysis(entry_id: int) -> bool:
    with _connect() as conn:
        cur = conn.execute("DELETE FROM analyses WHERE id = ?", (entry_id,))
        conn.commit()
        return cur.rowcount > 0
