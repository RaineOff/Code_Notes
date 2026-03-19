from datetime import datetime

class Note:

    def __init__(self, title, content, language="text", created_date=None):
        self.title = title
        self.content = content
        self.language = language
        self.created_date = created_date or datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            "title": self.title,
            "content": self.content,
            "language": self.language,
            "created_date": self.created_date
        }

    @staticmethod
    def from_dict(data):
        return Note(
            data["title"],
            data["content"],
            data.get("language", "text"),
            data.get("created_date")
        )