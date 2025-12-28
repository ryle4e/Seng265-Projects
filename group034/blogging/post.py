import datetime

class Post:
    def __init__(self, code: int, title: str, text: str):
        self.code = code
        self.title = title
        self.text = text
        self.creation = datetime.datetime.now()
        self.update = self.creation

    # update content of post if given title and text is valid
    def update_content(self, title: str = "", text: str = ""):
        changed = False
        if title != "" and title != self.title:
            self.title = title
            changed = True
        if text != "" and text != self.text:
            self.text = text
            changed = True
        if changed:
            self.update = datetime.datetime.now()
        return changed

    def __eq__(self, other):
        return self.code == other.code and self.title == other.title and self.text == other.text

    def __str__(self):
        return f"code: {self.code}, title: {self.title}, text: {self.text}"

    def __repr__(self):
        return f'Post({self.code!r}, {self.title!r}, {self.text!r})'
