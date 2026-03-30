class InvestmentAccount():
    def __init__(self):
        self.__accounts = {}
    def open_investment(self,account_id: str, initial_capital: float):
        if account_id in self.__accounts:
            print(f"Ошибка: счёт {account_id} уже существует!")
        else:
            self.__accounts[account_id] = initial_capital
            print(f'счет {account_id} открыт')
    def invest_more(self, account_id: str, amount: float) -> None:
        if account_id not in self.__accounts:
            print(f"Ошибка: счёт {account_id} не найден!")
        else:
            self.__accounts[account_id] += amount
            print(f"Счёт {account_id} пополнен на {amount}. Новый баланс: {self.__accounts[account_id]}")
    def withdraw_profit(self, account_id: str, amount: float) -> None:
        if account_id not in self.__accounts:
            print(f"Ошибка: счёт {account_id} не найден!")
        elif self.__accounts[account_id] < amount:
            print(f"Ошибка: недостаточно средств на счёте {account_id}! Баланс: {self.__accounts[account_id]}")
        else:
            self.__accounts[account_id] -= amount
            print(f"Счёт {account_id}: снято {amount}. Остаток: {self.__accounts[account_id]}")

    def check_investment_balance(self, account_id: str) -> None:
        if account_id not in self.__accounts:
            print(f"Ошибка: счёт {account_id} не существует!")
        else:
            print(f"Баланс счёта {account_id}: {self.__accounts[account_id]}")

    @property
    def accounts(self) -> dict[str, float]:
        return dict(self.__accounts)
