import tkinter as tk

class SearchDialog:

    def __init__(self, parent, callback):

        self.top = tk.Toplevel(parent)
        self.top.title("Поиск")

        self.callback = callback

        tk.Label(self.top, text="Найти:").pack()

        self.entry = tk.Entry(self.top)
        self.entry.pack()

        tk.Button(self.top, text="Поиск", command=self.search).pack()

    def search(self):
        query = self.entry.get()
        self.callback(query)
        self.top.destroy()
