import tkinter as tk


class EditorWidget:

    def __init__(self, parent):

        self.frame = tk.Frame(parent)

        self.line_numbers = tk.Text(
            self.frame,
            width=4,
            bg="#2b2b2b",
            fg="gray",
            state="disabled"
        )

        self.text = tk.Text(
            self.frame,
            bg="#1e1e1e",
            fg="white",
            insertbackground="white",
            undo=True
        )

        self.line_numbers.pack(side="left", fill="y")
        self.text.pack(side="right", fill="both", expand=True)

        self.text.bind("<KeyRelease>", self.on_key_release)

        self.last_saved_content = ""
        self.file_path = None
        self.after_id = None

    def update_lines(self, event=None):

        lines = self.text.get("1.0", "end").count("\n")

        self.line_numbers.config(state="normal")
        self.line_numbers.delete("1.0", "end")

        for i in range(1, lines + 1):
            self.line_numbers.insert("end", f"{i}\n")

        self.line_numbers.config(state="disabled")

    def get_text(self):
        return self.text.get("1.0", "end")

    def set_text(self, content):
        self.text.delete("1.0", "end")
        self.text.insert("1.0", content)
        self.update_lines()

    def schedule_autosave(self):
        if self.after_id:
            self.frame.after_cancel(self.after_id)

        self.after_id = self.frame.after(2000, self.autosave)

    def autosave(self):

        if self.file_path:
            content = self.get_text()

            if content != self.last_saved_content:
                with open(self.file_path, "w", encoding="utf-8") as f:
                    f.write(content)

                self.last_saved_content = content
                print("Autosaved")

    def on_key_release(self, event=None):
        self.update_lines()
        if hasattr(self, "syntax_service"):
            self.syntax_service.highlight(self.text)
        self.schedule_autosave()
