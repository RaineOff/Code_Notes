import tkinter as tk
from note_manager import NoteManager

class MainWindow:

    def __init__(self):

        self.manager = NoteManager()

        self.root = tk.Tk()
        self.root.title("Заметки программиста")

        # Title input
        self.title_entry = tk.Entry(self.root)
        self.title_entry.pack()

        # Content input
        self.content_text = tk.Text(self.root, height=5)
        self.content_text.pack()

        # Add button
        self.add_button = tk.Button(
            self.root,
            text="Добавить заметку",
            command=self.add_note
        )
        self.add_button.pack()

        # Notes list
        self.listbox = tk.Listbox(self.root)
        self.listbox.pack()

        self.listbox.bind("<<ListboxSelect>>", self.show_note)

        # Delete button
        self.delete_button = tk.Button(
            self.root,
            text="Удалить заметку",
            command=self.delete_note
        )
        self.delete_button.pack()

        # Note viewer
        self.viewer = tk.Text(self.root, height=10)
        self.viewer.pack()

    def add_note(self):

        title = self.title_entry.get()
        content = self.content_text.get("1.0", tk.END)

        if title:
            self.manager.add_note(title, content)
            self.update_list()

            self.title_entry.delete(0, tk.END)
            self.content_text.delete("1.0", tk.END)

    def delete_note(self):

        selected = self.listbox.curselection()

        if selected:
            index = selected[0]
            self.manager.delete_note(index)
            self.update_list()
            self.viewer.delete("1.0", tk.END)

    def show_note(self, event):

        selected = self.listbox.curselection()

        if selected:
            index = selected[0]
            note = self.manager.get_note(index)

            self.viewer.delete("1.0", tk.END)
            self.viewer.insert(tk.END, note.content)

    def update_list(self):

        self.listbox.delete(0, tk.END)

        for note in self.manager.get_notes():
            self.listbox.insert(tk.END, note.title)

    def run(self):
        self.root.mainloop()
