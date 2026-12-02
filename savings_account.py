from bank_account import Account
class SavingsAccount(Account):
    def init(self, owner: str, balance: float = 0):
        super().init(owner, balance)

    def add_interest(self):
        interest = self._balance * 0.05
        self._balance = round(self._balance + interest, 2)
        print(f"Начислено 5% ({interest}). Новый баланс: {self._balance}")

    if __name__ == " __main__":
        acc = Account("Zarrina", 1000)
        acc.deposit(500)
        print(acc)

        savings = SavingsAccount("Zarrina", 1000)
        savings.deposit(500)
        savings.add_interest()
        print(savings)