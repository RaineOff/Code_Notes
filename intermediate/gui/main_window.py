import tkinter as tk
from intermediate.services.note_manager import NoteManager
from intermediate.storage.storage_manager import StorageManager
from intermediate.gui.note_dialog import NoteDialog


class MainWindow:

    def __init__(self):

        self.manager = NoteManager()
        self.storage = StorageManager()

        self.root = tk.Tk()
        self.root.title("Programmer Notes - Intermediate")

        # Load data
        self.manager.notes = self.storage.load()

        # Search
        self.search_entry = tk.Entry(self.root)
        self.search_entry.pack()

        tk.Button(self.root, text="Search", command=self.search).pack()

        # List
        self.listbox = tk.Listbox(self.root)
        self.listbox.pack()
        self.listbox.bind("<<ListboxSelect>>", self.show_note)

        # Buttons
        tk.Button(self.root, text="Add", command=self.add_note).pack()
        tk.Button(self.root, text="Edit", command=self.edit_note).pack()
        tk.Button(self.root, text="Delete", command=self.delete_note).pack()
        tk.Button(self.root, text="Save", command=self.save_notes).pack()

        # Viewer
        self.viewer = tk.Text(self.root, height=10)
        self.viewer.pack()

        self.update_list()

    def update_list(self, notes=None):

        self.listbox.delete(0, tk.END)

        notes = notes or self.manager.get_notes()

        for note in notes:
            self.listbox.insert(tk.END, note.title)

    def add_note(self):

        dialog = NoteDialog(self.root)
        self.root.wait_window(dialog.top)

        if dialog.result:
            title, content, lang = dialog.result
            self.manager.add_note(title, content, lang)
            self.update_list()

    def edit_note(self):

        selected = self.listbox.curselection()

        if selected:
            index = selected[0]
            note = self.manager.get_notes()[index]

            dialog = NoteDialog(self.root, note)
            self.root.wait_window(dialog.top)

            if dialog.result:
                title, content, lang = dialog.result
                self.manager.update_note(index, title, content, lang)
                self.update_list()

    def delete_note(self):

        selected = self.listbox.curselection()

        if selected:
            self.manager.delete_note(selected[0])
            self.update_list()
            self.viewer.delete("1.0", tk.END)

    def show_note(self, event):

        selected = self.listbox.curselection()

        if selected:
            note = self.manager.get_notes()[selected[0]]
            self.viewer.delete("1.0", tk.END)
            self.viewer.insert(tk.END, note.content)

    def search(self):

        query = self.search_entry.get()
        results = self.manager.search_notes(query)
        self.update_list(results)

    def save_notes(self):

        self.storage.save(self.manager.get_notes())

    def run(self):
        self.root.mainloop()