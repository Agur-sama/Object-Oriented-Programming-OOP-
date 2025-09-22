# class TransportnoeSredstvo:
#     def __init__(self,tip,nomer):
#         self.__tip = tip 
#         self.__nomer = nomer
#         self.__istoriy_remonta = []
#     def dabav(self,data, opisanie):
#         self.__istoriy_remonta.append((data, opisanie))
#     def udali(self,index):
#         if 0 <= index < len(self.__istoriy_remonta):
#             self.__istoriy_remonta.pop(index)
#     def get_info(self):
#         return f'{self.__tip} {self.__nomer}'
    
class Vehicle:
    def __init__(self, type_, number):
        self.__type = type_ 
        self.__number = number
        self.__repair_history = []
    
    def add_repair(self, date, description):
        self.__repair_history.append((date, description))
    
    def remove_repair(self, index):
        if 0 <= index < len(self.__repair_history):
            self.__repair_history.pop(index)
    
    def get_info(self):
        return f'{self.__type} {self.__number}'