class SafeAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
        self.__history = []

    # Read-only balance property
    @property
    def balance(self):
        return self._balance

    # Read-only history property
    @property
    def history(self):
        return tuple(self.__history)

    # Deposit method
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount
        self.__history.append(("deposit", amount))

    # Withdraw method
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient balance")

        self._balance -= amount
        self.__history.append(("withdraw", amount))


acc = SafeAccount("Asha")

acc.deposit(100)
acc.withdraw(30)

print(acc.balance)
print(acc.history)