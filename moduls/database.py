import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path("instance/iptracex.db")


def get_connection():

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    with get_connection() as db:

        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip TEXT NOT NULL,
                country TEXT,
                isp TEXT,
                threat_status TEXT,
                created_at TEXT NOT NULL
            )
        """)


def save_history(data):

    with get_connection() as db:

        db.execute("""
            INSERT INTO history (
                ip, country, isp,
                threat_status, created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            data.get("ip"),
            data.get("country"),
            data.get("isp"),
            data.get("threat_status"),
            datetime.now(timezone.utc).isoformat()
        ))


def get_history(limit=50):

    with get_connection() as db:

        rows = db.execute("""
            SELECT * FROM history
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]

