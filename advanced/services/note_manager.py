class NoteManager:

    def __init__(self, database):
        self.db = database

    def save_note(self, title, content, path):
        self.db.add_note(title, content, path)

    def get_notes(self):
        return self.db.get_notes()