from typing import Any
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent / "teachers.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def close_db_connection(conn):
    conn.close()

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS teachers
                        (id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nume TEXT,
                        prenume TEXT,
                        materie TEXT,
                        email TEXT)
                        ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS students
                        (id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nume TEXT,
                        prenume TEXT,
                        clasa INTEGER,
                        teacher_id INTEGER,
                        FOREIGN KEY (teacher_id) REFERENCES teachers(id)
                        )
                        ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS grades
                        (id INTEGER PRIMARY KEY AUTOINCREMENT,
                        student_id INTEGER,
                        nota INTEGER,
                        FOREIGN KEY (student_id) REFERENCES students(id)
                        )
                        ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS homework
                        (id INTEGER PRIMARY KEY AUTOINCREMENT,
                        teacher_id INTEGER,
                        descriere TEXT,
                        FOREIGN KEY (teacher_id) REFERENCES teachers(id)
                        )
                        ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS schedule
                        (id INTEGER PRIMARY KEY AUTOINCREMENT,
                        student_id INTEGER,
                        zi TEXT,
                        ora TEXT,
                        FOREIGN KEY (student_id) REFERENCES students(id)
                        )
                        ''')
    conn.commit()
    close_db_connection(conn)

def row_to_dict(row: Any) -> dict | None:
    """Converteste un rand SQLite intr-un dict simplu pentru raspunsurile API."""
    if row is None:
        return None
    return dict(row)
