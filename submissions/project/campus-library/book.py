from item import Item


class Book(Item):
    # 1. __init__(self, title, author, copies=1): store all three on self
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self._copies = copies

    # 2. borrow(self): take one copy and return True, or return False if none are left
    def borrow(self):
        if self._copies > 0:
            self._copies -= 1
            return True
        else:
            return False

    # 3. give_back(self): put one copy back
    def give_back(self):
        self._copies += 1

    # 4. describe(self): return "Title by Author (N available)"
    @property
    def available(self):
        return self._copies

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"

    def loan_days(self):
        return 14

    # class method from_line(cls, line)
    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))