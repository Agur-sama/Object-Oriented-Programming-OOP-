from abc import ABC, abstractmethod

class BankAccount(ABC):
    @abstractmethod
    def calculate_interest(self):
        pass
    
    @abstractmethod
    def calculate_fees(self):
        pass

class SavingsAccount(BankAccount):
    def __init__(self, balance):
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def calculate_interest(self):
        return self.__balance * 0.03
    
    def calculate_fees(self):
        return 5

class CheckingAccount(BankAccount):
    def __init__(self, balance):
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def calculate_interest(self):
        return self.__balance * 0.01
    
    def calculate_fees(self):
        return 2

class InvestmentAccount(BankAccount):
    def __init__(self, balance):
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def calculate_interest(self):
        return self.__balance * 0.05
    
    def calculate_fees(self):
        return 10
