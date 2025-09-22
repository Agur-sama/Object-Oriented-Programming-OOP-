# class Auto:
#     def __init__(self,color): # сам обьект который будет создан
#         self.color = color
# colored_car = Auto('red')
# colored_car.color


# через DATACLASSES
# from dataclasses import dataclass
# @dataclass()
# class Auto:
#     color: str
#     manufacturer: str
#     series: str
#     fuel_type: str
# car = Auto('Green','Ford','Mustang','Gasoline')
# print(car)

# class AutoShort:
#     def __init__(self,color): # сам обьект который будет создан
#         self.color = color
#
# colored_car=AutoShort('red')
# print(colored_car.color)
# colored_car.color='Blue'
# print(colored_car.color)
# car1 = AutoShort('freem')
# car3= AutoShort('dddd')
# print(car1.color)


# # что-то непонятное для меня
# class AutoWithAlarm:
# # через name: type можно делать рекомендации типа
#     def __init__(self, color, alarm_sound: str):
#         self.color = color # Принимаем объект и записываем в него свойство
#         self.alarm_sound = alarm_sound
# # эта функция уйдет в каждый объект класса, он будет уметь еевызывать
#     def alarm(self):
#     # внутри этой функции можем обращаться к свойствам объекта
#         print(self.alarm_sound)
# my_new_car = AutoWithAlarm('red', 'beep-beep-beeeeeep')
# print(my_new_car.color)
# print(my_new_car.alarm())
# print(dir(AutoWithAlarm))
# #
# class Auto:
#     def __init__(self,color:str,name:str,alarm_sound:str):
#         self.name = name
#         self.color = color
#         self.alarm_sound = alarm_sound
#     def beep(self):
#         print(self.alarm_sound)
#
# class AutoWithAlarm(Auto):
#     def alarm(self):
#         print('piy-piy')
# car_sound = AutoWithAlarm('red','Polo','bepe')

# class GeneralAuto:
#     color = ''
#     name = ''
# # добавляем специфичную функцию, не свойственную всем автомобилям
# class AutoTransmissionCar(GeneralAuto):
#     def set_position(self, position):
#         if position == 'D': # движение вперёд
#             print(f'going forward')
# # дальше сложный код по выстановке автоматической трансмиссии
# class ManualTransmissionCar(GeneralAuto):
#     def set_transmission(self, step):
#         if step == 'R':
#             print('going backwards')
# # сложный код по переключению передачи

#
# class Auto:
#     def ride(self):
#         print("Едет")
#
#
# class Airplane:
#     def fly(self):
#         print('летит')
#
# class FlyCar(Auto, Airplane):
#     pass
# a = FlyCar()
# a.ride()
# a.fly()
# class Vector3D:
#     def __init__(self,x,y,z):
#         self.x,self.y,self.z = x, y, z
#     def __add__(self,other):
#         return Vector3D(self.x+other.x,self.y+other.y,self.z+other.z)
#     def __str__(self):
#         return f'{self.x,},{self.y},{self.z}'
# vec_1 = Vector3D(1,3,5)
# vec_2 = Vector3D(-5, -3,1)
# print(vec_1 + vec_2)


# class Triangle:
#     n_dots = 3
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
# tr_1 = Triangle(3, 4, 5)
# tr_2 = Triangle(6, 8, 11)
# print("Количество точек ", Triangle.n_dots)
# print("Стороны  tr_1:", tr_1.a, tr_1.b, tr_1.c)
# print("Стороны  tr_2:", tr_2.a, tr_2.b, tr_2.c)
# class Triangle:
#     n_dots = 3
#
#     def __init__(self, a, b, c):
#         if a + b <= c or a + c <= b or b + c <= a:
#             raise ValueError("triangle inequality does not hold")
#         self.a = a  # Сторона a
#         self.b = b  # Сторона b
#         self.c = c  # Сторона c
#         self.p = (self.a + self.b + self.c) / 2
#     def area(self):
#         return (self.p * (self.p - self.a) * (self.p - self.b) * (self.p - self.c)) ** 0.5

#
# class Rectangle(Triangle):
#     n_dots = 4
#     def __init__(self, a, b):
#         self.a = a  # Сторона a
#         self.b = b  # Сторона b
#     def area(self):
#         return self.a * self.b
# rect_1 = Rectangle(4, 5)
# rect_2 = Rectangle(6, 7)
#
# # Вычисление площади
# square_1 = rect_1.area()
# square_2 = rect_2.area()
#
# # Вывод информации
# print("Стороны  rect_1:", rect_1.a, rect_1.b)
# print("Площадь  rect_1:", square_1)
# print("Стороны  rect_2:", rect_2.a, rect_2.b)
# print("Площадь  rect_2:", square_2)

#
# class BaseFigure:
#     n_dots = None
#
#     def __init__(self):
#         self.validate()
#
#     def area(self):
#         raise NotImplementedError("бу")
#
#     def validate(self):
#         raise NotImplementedError("бу")
#
# # Пример использования базового класса
# base_figure = BaseFigure()  # Это вызовет NotImplementedError при создании экземпляра
#
# class Circle(BaseFigure):
#     n_dots = float('inf')
#     def __init__(self, r):
#         self.r = r
#         super().__init__()
#     def area(self):
#         return 3.14 * (self.r ** 2)
#     def validate(self):
#         pass
#
#
# # Примеры использования класса Circle
# circle = Circle(5)
# print("Circle area:", circle.area())  # Вывод площади круга
# circle.validate()  # Вызов метода validate, который ничего не делает


# class Triangle(BaseFigure):
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#         super().__init__()
#
#     def area(self):
#         s = (self.a + self.b + self.c) / 2
#         return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
#
#     def validate(self):
#         if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
#             raise ValueError("triangle inequality does not hold")
#         return self.a, self.b, self.c
#
# class Rectangle(BaseFigure):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#         super().__init__()
#     def area(self):
#         return self.width * self.height
#     def validate(self):
#         return self.width, self.height

# class Vector:
#     def __init__(self, coords):
#         self.coords = list(coords)
#     def __add__(self, other):
#         if len(self.coords) != len(other.coords):
#             raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
#         new_coords = [a + b for a, b in zip(self.coords, other.coords)]
#         return Vector(new_coords)
#     def __repr__(self):
#         return f"Vector({self.coords})" # тут я еще не совсем понял, но вроде для красоты нужен этот __repr__

# #
# class Vector:
#     def __init__(self, coords):
#         # Сохраняем координаты вектора в списке
#         self.coords = list(coords)
#
#     def __add__(self, other):
#         # Проверяем, что другие векторы имеют одинаковую длину
#         if len(self.coords) != len(other.coords):
#             raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
#
#         # Складываем соответствующие координаты
#         new_coords = [a + b for a, b in zip(self.coords, other.coords)]
#         return Vector(new_coords)  # Возвращаем новый объект Vector
#
#     def __mul__(self, other):
#         if isinstance(other, Vector):
#             if len(self.coords) != len(other.coords):
#                 raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
#             return sum(a * b for a, b in zip(self.coords, other.coords))
#         elif isinstance(other, (int, float)):
#             new_coords = [a * other for a in self.coords]
#             return Vector(new_coords)
#         else:
#             raise TypeError("Unsupported type for multiplication")
#     def __repr__(self):
#         return f"[{', '.join(map(str, self.coords))}]"


# # Примеры использования класса Vector
# v1 = Vector([1, 2, 3])
# print(v1)  # Вывод: [1, 2, 3]
#
# vec = Vector([1])
# print(vec)  # Вывод: [1]
#
# # Пример сложения векторов
# v2 = Vector([2, 3, 4])
# result = v1 + v2  # Складываем два вектора
# print(result)  # Вывод: [3, 5, 7]
#
# # Пример, который должен вызвать ошибку
# try:
#     v3 = Vector([1, 2])
#     v4 = Vector([1, 2, 3])
#     result_error = v3 + v4  # Это вызовет ошибку
# except ValueError as e:
#     print(e)  # Вывод: left and right lengths differ: 2 != 3

# # Примеры использования класса Vector
# v1 = Vector([1, 2, 3])
# v2 = Vector([2, 3, 4])
# result = v1 + v2  # Складываем два вектора
# print(result)  # Вывод: Vector([3, 5, 7])
#
# # Пример, который должен вызвать ошибку
# try:
#     v3 = Vector([1, 2])
#     v4 = Vector([1, 2, 3])
#     result_error = v3 + v4  # Это вызовет ошибку
# except ValueError as e:
#     print(e)  # Вывод: left and right lengths differ: 2 != 3
#
# import math
#
# class Vector:
#     def __init__(self, coords):
#         self.coords = list(coords)
#     def __add__(self, other):
#         if len(self.coords) != len(other.coords):
#             raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
#         new_coords = [a + b for a, b in zip(self.coords, other.coords)]
#         return Vector(new_coords)
#     def __mul__(self, other):
#         if isinstance(other, Vector):
#             if len(self.coords) != len(other.coords):
#                 raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
#             return sum(a * b for a, b in zip(self.coords, other.coords))
#         elif isinstance(other, (int, float)):
#             new_coords = [a * other for a in self.coords]
#             return Vector(new_coords)
#         else:
#             raise TypeError("Unsupported type for multiplication")
#     def __repr__(self):
#         return f"[{', '.join(map(str, self.coords))}]"
#     def __eq__(self, other):
#         if len(self.coords) != len(other.coords):
#             return False
#         return all(a == b for a, b in zip(self.coords, other.coords))
#
#     def __abs__(self):
#         return math.sqrt(sum(a ** 2 for a in self.coords))
#
#     def __repr__(self):
#         return f"Vector({self.coords})" # тут я еще не совсем понял, но вроде для красоты нужен этот __repr__


# декораторы
#
# class Vehicle():
#     def __init__(self,max_speed, mieage):
#         self.max_speed = max_speed
#         self.mieage = mieage
#
# ms = Vehicle('122','ddd')
# print(ms.mieage)


# class Vehicle():
#     pass
#
# class Vehicle:
#
#     def __init__(self, name, max_speed, mileage, color='white'):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage
#         self.color = color
#
#     def seating_capacity(self, capacity):
#         return f"The seating capacity of a {self.name} is {capacity} passengers"
#
#
# class Bus(Vehicle):
#     def seating_capacity(self, capacity=50):
#         return f"The seating capacity of a {self.name} is {capacity} passengers"
# cicl = Bus('School Volvo',180,12)
# ms_bus = Bus('BIBA',120,12,'red')
# print(ms_bus.color)
# print(cicl.seating_capacity())
#
# class Vehicle:
#     def __init__(self, name, max_speed, mileage):
#         self.name = name  # Имя транспортного средства
#         self.max_speed = max_speed  # Максимальная скорость
#         self.mileage = mileage  # Пробег
#
#     def seating_capacity(self, capacity):
#         return f"The seating capacity of a {self.name} is {capacity} passengers"
#
#
# class Bus(Vehicle):
#     def seating_capacity(self, capacity=50):  # Значение по умолчанию 50
#         return f"The seating capacity of a bus is {capacity} passengers"
#
#
# # Пример использования класса Bus
# if __name__ == "__main__":
#     # Создаем экземпляр класса Bus
#     school_bus = Bus(name="School Volvo", max_speed=180, mileage=12)
#
#     # Выводим информацию о вместимости автобуса
#     print(school_bus.seating_capacity())  # Вызов метода с значением по умолчанию

# class Vehicle:
#     def __init__(self, max_speed, mileage):
#         """Инициализация атрибутов экземпляра."""
#         self.max_speed = max_speed  # Максимальная скорость
#         self.mileage = mileage  # Пробег
#
#     def display_info(self):
#         """Метод для отображения информации о транспортном средстве."""
#         print(f"Максимальная скорость: {self.max_speed} км/ч")
#         print(f"Пробег: {self.mileage} км")
#
# # Пример использования класса Vehicle
# if __name__ == "__main__":
#     # Создаем экземпляр класса Vehicle
#     my_car = Vehicle(max_speed=200, mileage=15000)
#
#     # Выводим информацию о транспортном средстве
#     my_car.display_info()

# class Vehicle:
#     def __init__(self, name, mileage, capacity):
#         self.name = name
#         self.mileage = mileage
#         self.capacity = capacity
#
#     def fare(self):
#         return self.capacity * 100
#
# class Bus(Vehicle):
#     def fare(self):
#         total = super().fare()
#         tatal_iltra = total + total * 0.1
#         return tatal_iltra
#
# School_bus = Bus("School Volvo", 12, 50)
# print("Total Bus fare is:", School_bus.fare())


# import random
#
#
# class Card:
#     NumsList = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
#     MastList = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
#
#     def __init__(self, value, suit):
#         self.value = value
#         self.suit = suit
#
#     def __str__(self):
#         return f"{self.value} of {self.suit}"
#
#
# class DeckOfCards:
#     def __init__(self):
#         self.cards = []
#         self.create_deck()
#
#     def create_deck(self):
#         # Создание колоды карт
#         for suit in Card.MastList:
#             for value in Card.NumsList:
#                 self.cards.append(Card(value, suit))
#
#     def shuffle_deck(self):
#         random.shuffle(self.cards)  # Перемешивание колоды
#
#     def draw_card(self, index):
#         if 0 < index <= len(self.cards):
#             card = self.cards[index - 1]
#             print(f"You drew: {card}")
#         else:
#             print("Invalid index! Please choose a number between 1 and 52.")
#
#
# if __name__ == "__main__":
#     deck = DeckOfCards()  # Создание колоды
#     deck.shuffle_deck()  # Перемешивание колоды
#
#     while True:
#         user_input = input("Enter the card number to draw (1-52) or 0 to exit: ")
#         if user_input.isdigit():
#             index = int(user_input)
#             if index == 0:
#                 print("Exiting the game.")
#                 break
#             else:
#                 deck.draw_card(index)
#         else:
#             print("Please enter a valid number.")


# import random
#
# class Card:
#     NumsList = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
#     MastList = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
#
#     def __init__(self, value, su):
#         self.value = value
#         self.su = su
#
#     def __str__(self):
#         return f'{self.value} {self.su}'
#
#
# class DeckOfCards:
#     def __init__(self):
#         self.pole = []
#         self.deck_creat()
#     def deck_creat(self):
#         for su in Card.MastList:
#             for value in Card.NumsList:
#                 self.pole.append(Card(value,su))
#     def se(self):
#         random.shuffle(self.pole)
#     def draw(self,index):
#         if 0 < index < len(self.pole):
#             card = self.pole[index - 1]
#             print(card)
#         else:
#             print("Инвалид не индекс, в колоде 52 карт...")
#
# pip = DeckOfCards()
# pip.se()
# while True:
#     user_input = input(":Введите число от 1-52 для выбора получения случайно карты или же 0, если хотите выйти ")
#     if user_input.isdigit():
#         index = int(user_input)
#         if index == 0:
#             print("Игра окончена.")
#             break
#         else:
#             pip.draw(index)
#     else:
#         print("Ну ты даешь...")

# if __name__ == "__main__":
#     deck = DeckOfCards()  # Создание колоды
#     deck.se()  # Перемешивание колоды
#
#     while True:
#         user_input = input("Enter the card number to draw (1-52) or 0 to exit: ")
#         if user_input.isdigit():
#             index = int(user_input)
#             if index == 0:
#                 print("Exiting the game.")
#                 break
#             else:
#                 deck.draw(index)
#         else:
#             print("Please enter a valid number.")

