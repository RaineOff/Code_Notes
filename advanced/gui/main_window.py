import tkinter as tk
from tkinter import filedialog
from advanced.gui.editor_widget import EditorWidget
from advanced.gui.tabs_manager import TabsManager
from advanced.gui.search_dialog import SearchDialog
from advanced.services.search_service import SearchService
from advanced.services.syntax_service import SyntaxService
from advanced.controllers.main_controller import MainController

class MainWindow:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("Code Notes PRO")
        self.root.geometry("1000x700")

        self.controller = MainController()

        self.search_service = SearchService()
        self.syntax_service = SyntaxService()

        self.create_menu()

        self.tabs = TabsManager(self.root)
        self.tabs.notebook.pack(fill="both", expand=True)

        self.new_tab()

    def create_menu(self):

        menu = tk.Menu(self.root)
        self.root.config(menu=menu)

        # FILE
        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Файл", menu=file_menu)

        file_menu.add_command(label="Новый", command=self.new_tab)
        file_menu.add_command(label="Открыть", command=self.open_file)
        file_menu.add_command(label="Сохранить", command=self.save_file)
        file_menu.add_command(label="Сохранить как...", command=self.save_as)

        # EDIT
        edit_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Изменить", menu=edit_menu)

        edit_menu.add_command(label="Найти", command=self.open_search)

    def new_tab(self):
        editor = EditorWidget(self.root)
        self.tabs.add_tab(editor, "Безымянный")
        editor.syntax_service = self.syntax_service

    def open_file(self):
        path = filedialog.askopenfilename()

        if path:
            note = self.controller.open_file(path)

            editor = EditorWidget(self.root)
            editor.set_text(note.content)

            editor.note = note
            editor.syntax_service = self.syntax_service  # ВАЖНО

            self.tabs.add_tab(editor, note.title)

            self.syntax_service.highlight(editor.text)

    def save_file(self):

        editor = self.tabs.get_current_tab()

        if hasattr(editor, "note") and editor.note.file_path:
            editor.note.content = editor.get_text()
            self.controller.save_note(editor.note)
        else:
            self.save_as()

    def save_as(self):

        editor = self.tabs.get_current_tab()

        path = filedialog.asksaveasfilename()

        if path:
            content = editor.get_text()

            from advanced.models.note import Note
            note = Note(
                title=path.split("/")[-1],
                content=content,
                file_path=path
            )

            editor.note = note

            self.controller.save_note(note)

            self.tabs.notebook.tab(
                self.tabs.notebook.select(),
                text=note.title
            )

    def open_search(self):
        SearchDialog(self.root, self.search)

    def search(self, query):
        editor = self.tabs.get_current_tab()
        self.search_service.find(editor.text, query)

    def run(self):
        self.root.mainloop()
