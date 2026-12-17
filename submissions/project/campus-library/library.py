class Library:
    def __init__(self, name):
        self.name = name
        self._items = []

    # add(item), find(title) and report()

    def add(self, item):
        self._items.append(item)

    def find(self, title):
        for item in self._items:
            if item.title == title:
                return item
        return None

    def report(self):
        result = self.name + ":"
        for item in self._items:
            result += f"\n- {item.describe()}, {item.loan_days()} days"
        return result