from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self.copies = copies

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        return False

    def give_back(self):
        self.copies += 1

    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"

    def loan_days(self):
        return 14

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.copies})"

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))