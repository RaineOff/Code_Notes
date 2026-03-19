class SearchService:

    def find(self, text_widget, query):

        text_widget.tag_remove("highlight", "1.0", "end")

        start = "1.0"
        while True:
            start = text_widget.search(query, start, stopindex="end")

            if not start:
                break

            end = f"{start}+{len(query)}c"

            text_widget.tag_add("highlight", start, end)
            start = end

        text_widget.tag_config("highlight", background="yellow")
