
import sqlite3
from datetime import datetime, timezone

DB_NAME = "learnmind.db"

def save_evaluation(user_id, model, score, notes=""):
    if not user_id or not model:
        return False

    if not isinstance(score, (int, float)):
        return False

    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS model_evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                model TEXT NOT NULL,
                score REAL NOT NULL,
                notes TEXT,
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            INSERT INTO model_evaluations
            (user_id, model, score, notes, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            user_id,
            model,
            score,
            notes,
            datetime.now(timezone.utc).isoformat()
        ))

    return True

def get_evaluations(user_id, limit=20):
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute("""
            SELECT model, score, notes, created_at
            FROM model_evaluations
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (user_id, limit)).fetchall()

    return [
        {
            "model": row[0],
            "score": row[1],
            "notes": row[2],
            "created_at": row[3]
        }
        for row in rows
    ]
  
