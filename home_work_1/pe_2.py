# class Zapchast:
#     def __init__(self,nazvanie, kolichestvo=0):
#         self.__nazvanie = nazvanie
#         self.__kolichestvo = kolichestvo
#     def uvellichit(self, kol):
#         if kol > 0:
#             self.__kolichestvo += kol
#     def umenshit(self, kol):
#         if 0 < kol <= self.__kolichestvo:
#             self.__kolichestvo -= kol
#     def poluchit_ostatok(self):
#         return self.__kolichestvo
#     def get_info(self):
#         return f"{self.__nazvanie} : {self.__kolichestvo} шт"
    

# pe_2.py
class SparePart:
    def __init__(self, name, quantity=0):
        self.__name = name
        self.__quantity = quantity
    
    def increase(self, amount):
        if amount > 0:
            self.__quantity += amount
    
    def decrease(self, amount):
        if 0 < amount <= self.__quantity:
            self.__quantity -= amount
    
    def get_balance(self):
        return self.__quantity
    
    def get_info(self):
        return f"{self.__name} : {self.__quantity} pcs"