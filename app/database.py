import sqlite3

DATABASE = "tasks.db"

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    connection = get_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            due_date TEXT DEFAULT '',
            completed INTEGER DEFAULT 0
        )
    """)
    connection.commit()
    connection.close()

def get_all_tasks():
    connection = get_connection()
    rows = connection.execute(
        "SELECT * FROM tasks ORDER BY id"
    ).fetchall()
    connection.close()
    return [dict(row) for row in rows]
