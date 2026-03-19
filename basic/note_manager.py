from note import Note

class NoteManager:

    def __init__(self):
        self.notes = []

    def add_note(self, title, content):
        note = Note(title, content)
        self.notes.append(note)

    def delete_note(self, index):
        if 0 <= index < len(self.notes):
            del self.notes[index]

    def get_notes(self):
        return self.notes

    def get_note(self, index):
        if 0 <= index < len(self.notes):
            return self.notes[index]
        return None