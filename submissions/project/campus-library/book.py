from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self.copies = copies

    @classmethod
    def from_line(cls, text):
        title, author, copies = text.split(";")
        return cls(title, author, int(copies))

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        return False

    def loan_days(self):
        return 14

    def __eq__(self, other):
        return (
            isinstance(other, Book)
            and self.title == other.title
            and self.author == other.author
        )