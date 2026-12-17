class Book:
    # 1. __init__(self, title, author, copies=1): store all three on self
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self.copies = copies

    # 2. borrow(self): take one copy and return True, or return False if none are left
    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        else:
            return False

    # 3. give_back(self): put one copy back
    def give_back(self):
        self.copies += 1

    # 4. describe(self): return "Title by Author (N available)"
    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"