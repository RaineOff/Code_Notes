from advanced.models.note import Note
from advanced.storage.database import Database
from advanced.storage.file_handler import FileHandler
from advanced.services.note_manager import NoteManager


class MainController:

    def __init__(self):
        self.db = Database()
        self.file_handler = FileHandler()
        self.note_manager = NoteManager(self.db)

    def open_file(self, path):

        content = self.file_handler.open_file(path)

        note = Note(
            title=path.split("/")[-1],
            content=content,
            file_path=path
        )

        return note

    def save_note(self, note):

        self.file_handler.save_file(note.file_path, note.content)

        self.note_manager.save_note(
            note.title,
            note.content,
            note.file_path
        )