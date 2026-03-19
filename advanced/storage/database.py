import sqlite3

class Database:

    def __init__(self, db_name="data/notes.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY,
            title TEXT,
            content TEXT,
            file_path TEXT
        )
        """
        self.conn.execute(query)

    def add_note(self, title, content, file_path):
        self.conn.execute(
            "INSERT INTO notes (title, content, file_path) VALUES (?, ?, ?)",
            (title, content, file_path)
        )
        self.conn.commit()

    def get_notes(self):
        return self.conn.execute("SELECT * FROM notes").fetchall()
