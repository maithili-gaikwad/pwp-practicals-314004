class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid or insufficient balance")

    def get_balance(self):
        return self.__balance

acc = BankAccount("Sneha", 10000)
acc.deposit(2500)
acc.withdraw(4000)
print("Owner:", acc.owner)
print("Balance via getter:", acc.get_balance())

try:
    print(acc.__balance)
except AttributeError as err:
    print("Direct access blocked (Data Hiding):", err)
