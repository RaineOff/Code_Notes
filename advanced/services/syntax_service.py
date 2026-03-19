import re

class SyntaxService:

    KEYWORDS = [
        "def", "class", "import", "for", "while",
        "if", "else", "return", "from", "as"
    ]

    def highlight(self, text_widget):

        # очищаем старую подсветку
        text_widget.tag_remove("keyword", "1.0", "end")

        content = text_widget.get("1.0", "end")

        for word in self.KEYWORDS:
            for match in re.finditer(rf"\b{word}\b", content):

                start_index = f"1.0+{match.start()}c"
                end_index = f"1.0+{match.end()}c"

                text_widget.tag_add("keyword", start_index, end_index)

        text_widget.tag_config("keyword", foreground="#569CD6")
