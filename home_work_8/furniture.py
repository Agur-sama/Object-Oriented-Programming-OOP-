class Furniture:
    def __init__(self, material, color, price, weight, height, assembly_time):
        self.__material = material
        self.__color = color
        self.__price = price
        self.__weight = weight
        self.__height = height
        self.__assembly_time = assembly_time
    

    def get_material(self):
        return self.__material
    def get_color(self):
        return self.__color    
    def get_price(self):
        return self.__price
    def get_weight(self):
        return self.__weight
    def get_height(self):
        return self.__height
    def get_assembly_time(self):
        return self.__assembly_time


    def set_material(self, material):
        self.__material = material    
    def set_color(self, color):
        self.__color = color   
    def set_price(self, price):
        if price >= 0:
            self.__price = price
        else:
            print("не может быть отрицательной")
    
    def set_weight(self, weight):
        if weight > 0:
            self.__weight = weight
        else:
            print("должен быть положительным")
    
    def set_height(self, height):
        if height >= 0:
            self.__height = height
        else:
            print("не может быть отрицательной")
    
    def set_assembly_time(self, assembly_time):
        if assembly_time >= 0:
            self.__assembly_time = assembly_time
        else:
            print("не может быть отрицательным")
    
    def spec(self):
        print(f"Материал: {self.__material}, Цвет: {self.__color}, Цена: {self.__price} руб.")
        print(f"Вес: {self.__weight} кг, Высота: {self.__height} см, Время сборки: {self.__assembly_time} мин")
    
    def category(self):
        return "Мебель"
    
    def indoor_use(self):
        return "Да"
    
    def calculate(self):
        if self.__weight > 0:
            return self.__price / self.__weight
        return 0


class Chair(Furniture):
    def __init__(self, material, color, price):
        super().__init__(material, color, price, weight=5, height=80, assembly_time=15)
    
    def category(self):
        return "Сидячая мебель"

    def indoor_use(self):
        return "Да, для внутреннего использования"
    
    def calculate(self):
        return self.get_price() / 500


class Table(Furniture):
    def __init__(self, material, color, price):
        super().__init__(material, color, price, weight=20, height=75, assembly_time=30)
    
    def category(self):
        return "Поверхность"
    
    def indoor_use(self):
        return "Да, для внутренних помещений"
    
    def calculate(self):
        return self.get_weight() / 2





