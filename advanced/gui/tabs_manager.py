import tkinter as tk
from tkinter import ttk

class TabsManager:

    def __init__(self, parent):

        self.notebook = ttk.Notebook(parent)
        self.tabs = []

    def add_tab(self, widget, title="Безымянный"):

        frame = tk.Frame(self.notebook)
        widget.frame.pack(in_=frame, fill="both", expand=True)

        self.notebook.add(frame, text=title)
        self.tabs.append(widget)

    def get_current_tab(self):
        index = self.notebook.index(self.notebook.select())
        return self.tabs[index]
