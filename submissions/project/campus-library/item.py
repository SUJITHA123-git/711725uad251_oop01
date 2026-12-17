from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # two abstract methods: describe and loan_days
    @abstractmethod
    def describe(self):
        pass

    @abstractmethod
    def loan_days(self):
        pass