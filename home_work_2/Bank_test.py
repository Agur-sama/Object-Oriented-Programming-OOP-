from Bank import SavingsAccount
from Bank import CheckingAccount
from Bank import InvestmentAccount


savings = SavingsAccount(1000)
checking = CheckingAccount(2000)
investment = InvestmentAccount(5000)

print("Сберегательный счет")
print("Баланс сберегательного счета:", savings.get_balance())
print("Проценты:", savings.calculate_interest())
print("Комиссии:", savings.calculate_fees())
print()

print("Текущий счет")
print("Баланс текущего счета:", checking.get_balance())
print("Проценты:", checking.calculate_interest())
print("Комиссии:", checking.calculate_fees())
print()

print("Инвестиционный счет")
print("Баланс инвестиционного счета:", investment.get_balance())
print("Проценты:", investment.calculate_interest())
print("Комиссии:", investment.calculate_fees())
print()

print("Сводная информация по всем счетам")
accounts = [
    ("Сберегательный", savings),
    ("Текущий", checking), 
    ("Инвестиционный", investment)
]

for account_name, account in accounts:
    print(f"{account_name} счет:")
    print(f"  Баланс: {account.get_balance()}")
    print(f"  Проценты: {account.calculate_interest()}")
    print(f"  Комиссии: {account.calculate_fees()}")
    print(f"  Чистая прибыль: {account.calculate_interest() - account.calculate_fees()}")
    print()
