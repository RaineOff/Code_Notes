from intermediate.models.note import Note

class NoteManager:

    def __init__(self):
        self.notes = []

    def add_note(self, title, content, language):
        note = Note(title, content, language)
        self.notes.append(note)

    def delete_note(self, index):
        if 0 <= index < len(self.notes):
            del self.notes[index]

    def update_note(self, index, title, content, language):
        if 0 <= index < len(self.notes):
            self.notes[index].title = title
            self.notes[index].content = content
            self.notes[index].language = language

    def get_notes(self):
        return self.notes

    def search_notes(self, query):
        return [n for n in self.notes if query.lower() in n.title.lower()]