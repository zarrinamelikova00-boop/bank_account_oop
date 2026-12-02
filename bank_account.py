class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Деньги успешно добавлены!")
        else:
            print("Сумма должна быть больше нуля!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Деньги успешно сняты!")
        else:
            print("Недостаточно средств!")

    def __str__(self):
        return f"Владелец: {self.owner}, Баланс: {self.__balance}"


account = Account("Zarrina", 1000)

print(account)

account.deposit(500)
account.withdraw(200)

print(account)