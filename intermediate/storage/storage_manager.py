import json
from intermediate.models.note import Note

class StorageManager:

    def save(self, notes, filename="data/notes.json"):

        data = [note.to_dict() for note in notes]

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load(self, filename="data/notes.json"):

        try:
            with open(filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Note.from_dict(n) for n in data]
        except:
            return []