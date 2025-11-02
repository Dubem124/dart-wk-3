class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)

class CheckingAccount(BankAccount):
    def withdraw(self, amount):
        fee = 1.5
        total = amount + fee
        if total <= self.get_balance():
            # Accessing private variable using name mangling
            self._BankAccount__balance -= total
if __name__ == "__main__":
    savings = SavingsAccount("Precious", 1000, 0.05)
    savings.apply_interest()
    print(f"Savings Balance: {savings.get_balance()}")

    checking = CheckingAccount("Precious", 1000)
    checking.withdraw(100)
    print(f"Checking Balance: {checking.get_balance()}")
