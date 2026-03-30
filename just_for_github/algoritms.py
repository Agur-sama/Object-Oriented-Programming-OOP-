class Node():
    def __init__(self,val):
        self.val = val
        self.next = None

class Steck():
    def __inti__(self):
        self.head = None
        self.leight = 0

    def is_emt(self):
        return self.head == None

    def push(self,val):
        if self.is_emt():
            self.leight += 1
            self.head = Node(val)
        else:
            poi = self.head
            self.leight += 1
            self.head = Node(val)
            self.head.link = poi



from functools import reduce

def peremboj(x, y):
    return x * y

def pipipapypa(iterable):
    return reduce(peremboj, iterable)

input_1 = [1, 4, 7, 2]
print(pipipapypa(input_1))

input_2 = range(3, 6)
print(pipipapypa(input_2))


from functools import partial


def lamorgini(a, b=7, c=6):
    return a * 3 + b * 2 + c

kopeyka = partial(lamorgini, b=7, c=6)

a_input = int(input("введите значение пж "))
result = kopeyka(a_input)
print(result)


from functools import cmp_to_key


def sravnyaka(x, y):
    if x < y:
        return -1
    elif x > y:
        return 1
    else:
        return 0

def bibob():
    numbers = [45, 78, 813, 56, 126]
    sorted_numbers = sorted(numbers, key=cmp_to_key(sravnyaka))
    min_number = sorted_numbers[0]
    max_number = sorted_numbers[-1]
    print(min_number)
    print(max_number)


bibob()

class Distance:
    def __init__(self, meter, santimeter):
        self.meter = meter
        self.santimeter = santimeter
        self.normalize()

    def normalize(self):
        if self.santimeter >= 100:
            additional_meters = self.santimeter // 100
            self.meter += additional_meters
            self.santimeter = self.santimeter % 100

    def __add__(self, other):
        if isinstance(other, Distance):
            new_meter = self.meter + other.meter
            new_santimeter = self.santimeter + other.santimeter
            return Distance(new_meter, new_santimeter)
        return NotImplemented

    def __str__(self):
        return "meter: {} santimeter: {}".format(self.meter, self.santimeter)

    def __ge__(self, other):
        if isinstance(other, Distance):
            pip_santimeters_self = self.meter * 100 + self.santimeter
            total_santimeters_other = other.meter * 100 + other.santimeter
            if pip_santimeters_self >= total_santimeters_other:
                print("Да, {} >= {}".format(self, other))
                return True
            else:
                print("Нет, {} < {}".format(self, other))
                return False
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Distance):
            pip_santimeters_self = self.meter * 100 + self.santimeter
            total_santimeters_other = other.meter * 100 + other.santimeter
            if pip_santimeters_self <= total_santimeters_other:
                print("Да, {} <= {}".format(self, other))
                return True
            else:
                print("Нет, {} > {}".format(self, other))
                return False
        return NotImplemented

d1=Distance(3,67)
d2=Distance(4,87)
print("d1 = {}".format(d1))
print("d2 = {}".format(d2))
d3=d1+d2
print("d3 = {}".format(d3))


d1=Distance(5,75)
d2=Distance(4,47)
d3=d1+d2
d1>=d2
d1>=d3
d1<=d3



class invertClass:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

    def __invert__(self):
        if isinstance(self.value, str):
            inverted = ''.join(self.value[i] for i in range(len(self.value) - 1, -1, -1) if (len(self.value) - 1 - i) % 2 == 0)
            return inverted
        elif isinstance(self.value, (int, float)):
            disa = str(self.value)
            str_value = disa.replace('.', '')
            inverted = ''.join(str_value[i] for i in range(len(str_value) -1 , -1, -1) if (len(str_value) - 1 - i) % 2 == 0)
            if '.' in str(self.value):
                inverted = inverted[:-1] + '.' + inverted[-1] if len(inverted) > 1 else inverted
            return inverted[:-1]
        return None

invrt1 = invertClass('Hello, George')
invrt2 = invertClass(1.234567)

invertedValue1 = ~invrt1
invertedValue2 = ~invrt2

print(invertedValue1)
print(invertedValue2)







class Number:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y

    def __eq__(self, other):
        if not isinstance(other, Number):
            return NotImplemented
        return self.__x == other.__x and self.__y == other.__y




class MyClass:
    def __init__(self):
        self._value = None

    def get_value(self):
        return self._value

    def set_value(self, value):
        self._value = value

    def del_value(self):
        del self._value
#
#     value = property(get_value, set_value, del_value, "This is 'value' property.")

import ipython_memory_usage.ipython_memory_usage as imu
import time

def unslotted_fn():
    class UnSlottedClass:
        def __init__(self, i):
            self.value = i

    unslotted = []
    for i in range(1_000_000):
        unslotted.append(UnSlottedClass(i))
    return unslotted

def slotted_fn():
    class SlottedClass:
        __slots__ = ['value']  # Используем только attrib 'value'

        def __init__(self, i):
            self.value = i

    slotted = []
    for i in range(1_000_000):
        slotted.append(SlottedClass(i))
    return slotted

# Начинаем отслеживание использования памяти
imu.start_watching_memory()

# Измеряем время выполнения и использование памяти для unslotted_fn
start_time_unslotted = time.time()
unslotted_objects = unslotted_fn()
end_time_unslotted = time.time()
execution_time_unslotted = end_time_unslotted - start_time_unslotted

# Запускаем garbage collector для освобождения памяти
import gc
gc.collect()

# Измеряем время выполнения и использование памяти для slotted_fn
start_time_slotted = time.time()
slotted_objects = slotted_fn()
end_time_slotted = time.time()
execution_time_slotted = end_time_slotted - start_time_slotted

# Завершаем отслеживание использования памяти
imu.stop_watching_memory()

# Вывод результатов
print(f"Время выполнения unslotted_fn: {execution_time_unslotted:.4f} секунд")
print(f"Время выполнения slotted_fn: {execution_time_slotted:.4f} секунд")

# Сравниваем объем памяти
imu.memory_usage()

import math
from functools import wraps
#
def debug_decorator(func):
    @wraps(func)
    def wrapper(self):
        # Получаем координаты вектора
        x, y = self.x, self.y
        # Выводим информацию о декорируемой функции и ее аргументе
        print(f"Вызвали функцию {func.__name__}(), с параметрами ({x}, {y})")
        return func(self)
    return wrapper

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Экземпляр {self.__class__.__name__} класса Vector имеет координаты ({self.x}; {self.y})"

    @debug_decorator
    def norm(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

# Пример использования
A = Vector(4, -3)
print(A)
print(A.norm())  # Выводит модуль вектора A
# B = Vector(4, -8)
# print(B)  # Печатает информацию о векторе B

class PrimeNumbers:
    def __init__(self, n):
        self.n = n
        self.current = 1  # Начальное значение для поиска простых чисел

    def is_prime(self, num):
        """Проверяет, является ли число простым."""
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def __iter__(self):
        return self

    def __next__(self):
        self.current += 1
        while self.current <= self.n:
            if self.is_prime(self.current):
                return self.current
        raise StopIteration  # Если простых чисел больше нет

# Пример использования
n = int(input("Введите число n: "))  # Например, 17
prime_number_iterator = PrimeNumbers(n)
for number in prime_number_iterator:
    print(number)


def gen_iter(s):
    try:
        if not isinstance(s, str):
            raise ValueError("Входные данные должны быть строкой.")

        if len(s) == 0:
            raise ValueError("Строка не должна быть пустой.")

        for i in range(0, len(s), 2):
            yield s[i:i + 2]  # Возвращаем два символа за раз

        yield "Строка закончилась!"  # Сообщение о завершении

    except Exception as e:
        yield f"Ошибка: {str(e)}"


# Пример использования
for result in gen_iter('aeoui'):
    print(result)

for result in gen_iter('aeouih'):
    print(result)

for result in gen_iter('a'):
    print(result)

for result in gen_iter(''):
    print(result)

for result in gen_iter(123):  # Пример с ошибкой
    print(result)



import time
import GPUtil
from functools import lru_cache
from datetime import datetime

@lru_cache(maxsize=None)  # Неограниченный размер кэша
def temperature(timestamp):
    # Получаем информацию о GPU (включая температуру)
    gpus = GPUtil.getGPUs()
    if gpus:
        # Предполагается, что мы берем температуру первого GPU
        temp = gpus[0].temperature
        print(f"Время: {timestamp}, Температура CPU: {temp}°C")
        return temp
    else:
        print(f"Время: {timestamp}, Не удалось получить данные о температуре.")
        return None

def cur_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Основной цикл программы
for i in range(10):
    local_time = cur_time()  # Функция определения текущего времени
    temperature(local_time)   # Функция определения температуры CPU
    time.sleep(1)            # Задержка в 1 секунду

# Получение информации о работе кэша
print(temperature.cache_info())

class MyCustomList:
    def __init__(self, initial_list):
        self.data = initial_list

    def __getitem__(self, index):
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of range")
        return self.data[(index - 1)::-1]

    def __setitem__(self, index, value):
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of range")
        for i in range(index):
            self.data[i] = value

    def __delitem__(self, index):
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of range")
        del self.data[index-1]

    def __mul__(self, other):
        if len(self.data) != len(other.data):
            raise ValueError("Lists must be of the same length")
        return MyCustomList([a * b for a, b in zip(self.data, other.data)])

    def __repr__(self):
        return repr(self.data)

# Пример работы программы
list_one = MyCustomList([1, 2, 3, 4, 5, 6, 7, 8])  # инициализация 1 объекта класса
list_two = MyCustomList([1, 1, 2, 2, 3, 3, 0])      # инициализация 2 объекта класса

# Получение 5-ого элемента списка и всех предыдущих
print(list_one[5])  # Ожидается: [6, 5, 4, 3, 2, 1]

# Присвоение 3-ему и всем предыдущим элементам значения 0
list_one[3] = 0     # Изменяем элементы с индексами 0, 1, 2 и 3 на 0
print(list_one)     # Ожидается: [0, 0, 0, 0, 5, 6, 7, 8]

# Удаление 6-ого элемента списка
del list_one[6]    # Удаляем элемент с индексом 6
print(list_one)     # Ожидается: [0, 0, 0, 0, 5, 8]

# Печать результата умножения списков
print(list_one * list_two)  # Ожидается: [0, 0, 0, 0, 15, 24, 0]



import random

class Book:
    def __init__(self, title, author, desc=None):
        self.title = title
        self.author = author
        self.desc = desc if desc else f"Произведение: '{title}'; автор: {author}"
        self.uid = random.randint(1, 10000)  # Случайное целое значение от 1 до 10000

    def __repr__(self):
        return (f"Book(title='{self.title}', author='{self.author}', "
                f"desc='{self.desc}', uid={self.uid})")

    def __gt__(self, other):
        if isinstance(other, Book):
            return self.uid > other.uid
        return NotImplemented

# Пример работы программы
a = Book("Война и мир", "Л.Н.Толстой")
b = Book("Горе от ума", "Грибоедов", "Книга посла в Персию")

print(a)
print(b)
print(a > b)


