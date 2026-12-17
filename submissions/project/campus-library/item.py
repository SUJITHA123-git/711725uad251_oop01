class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def borrow(self):
        raise NotImplementedError

    def loan_days(self):
        raise NotImplementedError

    def __str__(self):
        return f"{self.title} by {self.author}"