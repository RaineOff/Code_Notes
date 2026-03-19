import tkinter as tk

class NoteDialog:

    def __init__(self, parent, note=None):

        self.top = tk.Toplevel(parent)
        self.top.title("Note")

        self.result = None

        # Title
        tk.Label(self.top, text="Title").pack()
        self.title_entry = tk.Entry(self.top)
        self.title_entry.pack()

        # Content
        tk.Label(self.top, text="Content").pack()
        self.content_text = tk.Text(self.top, height=10)
        self.content_text.pack()

        # Language
        tk.Label(self.top, text="Language").pack()
        self.lang_entry = tk.Entry(self.top)
        self.lang_entry.pack()

        if note:
            self.title_entry.insert(0, note.title)
            self.content_text.insert("1.0", note.content)
            self.lang_entry.insert(0, note.language)

        tk.Button(self.top, text="Save", command=self.save).pack()

    def save(self):
        self.result = (
            self.title_entry.get(),
            self.content_text.get("1.0", tk.END),
            self.lang_entry.get()
        )
        self.top.destroy()