# from datetime import date

# class Vehicle:
#     def __init__(self, brand: str, model: str, manufacture_date: date):
#         self.__brand = brand
#         self.__model = model
#         self.__manufacture_date = manufacture_date
    
#     def get_brand(self) -> str:
#         return self.__brand
    
#     def get_model(self) -> str:
#         return self.__model
    
#     def get_manufacture_date(self) -> date:
#         return self.__manufacture_date
    
#     def vehicle_age(self) -> int:
#         today = date.today()
#         age = today.year - self.__manufacture_date.year
        
#         if (today.month, today.day) < (self.__manufacture_date.month, self.__manufacture_date.day):
#             age -= 1
        
#         return age
    
#     def __str__(self) -> str:
#         return (f"Марка: {self.get_brand()}\n"
#                 f"Модель: {self.get_model()}\n"
#                 f"Дата производства: {self.get_manufacture_date()}\n"
#                 f"Возраст: {self.vehicle_age()} лет")



from datetime import date

class Vehicle:
    def __init__(self, brand: str, model: str, manufacture_date: date):
        self.__brand = brand
        self.__model = model
        self.__manufacture_date = manufacture_date
    
    def get_brand(self) -> str:
        return self.__brand
    
    def get_model(self) -> str:
        return self.__model
    
    def get_manufacture_date(self) -> date:
        return self.__manufacture_date
    
    def vehicle_age(self) -> int:
        today = date.today()
        age = today.year - self.__manufacture_date.year
        
        if (today.month, today.day) < (self.__manufacture_date.month, self.__manufacture_date.day):
            age -= 1
        
        return age
    
    def __str__(self) -> str:
        return (f"Марка: {self.get_brand()}\n"
                f"Модель: {self.get_model()}\n"
                f"Дата производства: {self.get_manufacture_date()}\n"
                f"Возраст: {self.vehicle_age()}")
