import hashlib
import sqlite3
from pathlib import Path

DATABASE_FILE = Path("taskino.db")


def get_connection():
    conn = sqlite3.connect(str(DATABASE_FILE))
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                title TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(username) REFERENCES users(username)
            )
            """
        )
    conn.close()


initialize_database()


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def register_user(username: str, password: str) -> bool:
    password_hash = hash_password(password)
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def validate_user(username: str, password: str) -> bool:
    password_hash = hash_password(password)
    conn = get_connection()
    row = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    conn.close()
    return row is not None and row["password_hash"] == password_hash


def get_tasks(username: str) -> list[dict]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, title, created_at FROM tasks WHERE username = ? ORDER BY id DESC",
        (username,),
    ).fetchall()
    conn.close()
    return [
        {"id": row["id"], "title": row["title"], "created_at": row["created_at"]}
        for row in rows
    ]


def add_task(username: str, title: str) -> None:
    conn = get_connection()
    with conn:
        conn.execute(
            "INSERT INTO tasks (username, title) VALUES (?, ?)",
            (username, title),
        )
    conn.close()


def delete_task(task_id: int) -> None:
    conn = get_connection()
    with conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.close()
