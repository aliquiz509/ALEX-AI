
import sqlite3
from pathlib import Path


class AlexMemory:

    def __init__(self, db_path=None):
        if db_path is None:
            db_path = Path(__file__).parent / "alex_memory.db"

        self.connection = sqlite3.connect(str(db_path))
        self.create_tables()

    def create_tables(self):
        with self.connection:
            self.connection.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_message TEXT NOT NULL,
                    alex_response TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save(self, message, response):
        with self.connection:
            self.connection.execute(
                """
                INSERT INTO conversations
                (user_message, alex_response)
                VALUES (?, ?)
                """,
                (message, response)
            )

    def history(self, limit=30):
        return self.connection.execute(
            """
            SELECT user_message, alex_response, created_at
            FROM conversations
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    def close(self):
        self.connection.close()

