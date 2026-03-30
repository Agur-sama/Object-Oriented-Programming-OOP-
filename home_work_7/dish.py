class Dishware():
    def __init__(self, name, material, capacity):
        self.__name = name
        self.__material = material
        self.__capacity = capacity

    def get_name(self): 
        return self.__name
    def get_material(self): 
        return self.__material
    def get_capactity(self): 
        return self.__capacity
    
    def setter_name(self,name):
        if name.strip(): self.__name = name
        else: print('Не может быть ничем')
    def setter_material(self,material):
        if material.strip(): self.__material = material
        else: print('Не может быть ничем')
    def setter_capacity(self,capacity):
        if capacity >= 0: self.__capacity = capacity
        else: print('это же вместительность')
    
    def serve(self):
        return "Используется"

    def __str__(self):
        return(f'{self.__name} ({self.__material},{self.__capacity})')

        
class Plate(Dishware):
    def __init__(self, name, material, capacity, diameter):
        super().__init__(name, material, capacity)
        self.__diameter = diameter
    
    def get_diameter(self):
        return self.__diameter

    def set_diameter(self, diameter):
        if diameter > 0:
            self.__diameter = diameter
        else:
            print("диаметр должен быть положительным")

    def serve(self):
        return "Подаёт еду"
def __str__(self):
        return f"Тарелка '{self.get_name()}' ({self.get_material()}, диаметр {self.__diameter}, {self.get_capacity()})"


class Cup(Dishware):
    def __init__(self, name, material, capacity):
        super().__init__(name, material, capacity)

    def serve(self):
        return "Наливают напиток"


class Bowl(Dishware):
    def __init__(self, name, material, capacity):
        super().__init__(name, material, capacity)

    def serve(self):
        return "Содержит суп"



  