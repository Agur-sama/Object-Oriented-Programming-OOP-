
import enum
import random
import math
from functools import wraps

# ---------------------- Enum ----------------------
class Weapon(enum.Enum):
    SWORD = enum.auto()
    BOW = enum.auto()
    DAGGER = enum.auto()
    CLUB = enum.auto()

for weapon in Weapon:
    print(f'{weapon.name}, {weapon.value}')

# ---------------------- Person ----------------------
class Person:
    def __init__(self, first_name, last_name, age, job):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.job = job
        self.full_name = f'{self.first_name} {self.last_name}'

    def __str__(self):
        return f'{self.full_name} ({self.age}) - {self.job}'

    def serialize(self, format_type='dict'):
        if format_type == 'dict':
            return {
                'first_name': self.first_name,
                'last_name': self.last_name,
                'age': self.age,
                'job': self.job,
                'full_name': self.full_name
            }
        elif format_type == 'tuple':
            return (self.first_name, self.last_name, self.age, self.job, self.full_name)
        else:
            raise ValueError("Invalid format type. Use 'dict' or 'tuple'.")

Dima = Person('Dima', 'Kuzov', 25, 'Data Scientist')
print(Dima)
print(Dima.serialize('dict'))
print(Dima.serialize('tuple'))

# ---------------------- Descriptor Example ----------------------
class Fifilp:
    def __get__(self, instance, owner):
        return self.value if hasattr(self, "value") else 0

    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise TypeError("Fuel Capacity can only be an integer")
        if value < 0:
            raise ValueError("Fuel Capacity can never be less than zero")
        self.value = value

    def __delete__(self, instance):
        self.value = None

class Car:
    fuel_cap = Fifilp()

    def __init__(self, make, model, fuel_capacity):
        self.make = make
        self.model = model
        self.fuel_cap = fuel_capacity

    def __str__(self):
        return f"{self.make} model {self.model} with a fuel capacity of {self.fuel_cap} ltr."

car = Car("BMW", "X7", 40)
print(car)
del car.fuel_cap
print(car.__dict__)

# ---------------------- Soldier and Battle ----------------------
class Soldier:
    def __init__(self, name='NoName', health=50):
        self.name = name
        self.health = health

    def attack(self, enemy):
        damage = random.randint(1, 20)
        enemy.health -= damage
        if enemy.health < 0:
            enemy.health = 0
        heal = random.randint(0, 5)
        self.health += heal
        print(f"{self.name} бьет {enemy.name}, {enemy.name} = {enemy.health}")

class Battle:
    def __init__(self, soldier1, soldier2):
        self.soldier1 = soldier1
        self.soldier2 = soldier2
        self.result = ""

    def battle(self):
        while self.soldier1.health > 0 and self.soldier2.health > 0:
            attacker = random.choice([self.soldier1, self.soldier2])
            defender = self.soldier2 if attacker is self.soldier1 else self.soldier1
            attacker.attack(defender)
            if defender.health == 0:
                self.result = f"{attacker.name} ПОБЕДИЛ"
                break

    def who_win(self):
        print(self.result)

first = Soldier('Mr. First', 35)
second = Soldier('Mr. Second')
b = Battle(first, second)
b.battle()
b.who_win()

# ---------------------- Vector ----------------------
def eto_decor(func):
    @wraps(func)
    def wrapper(self):
        x, y = self.x, self.y
        print(f'Вызвали функцию {func.__name__}() с параметрами ({x}, {y})')
        return func(self)
    return wrapper

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'Экземпляр {self.__class__.__name__} имеет координаты ({self.x}; {self.y})'

    @eto_decor
    def norm(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

A = Vector(4,-3)
print(A)
print(A.norm())

# ---------------------- PrimeNumbers ----------------------
class PrimeNumbers:
    def __init__(self, n):
        self.n = n
        self.current = 1

    def is_prime(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            self.current += 1
            if self.current > self.n:
                raise StopIteration
            if self.is_prime(self.current):
                return self.current

n = 20
prime_number_iterator = PrimeNumbers(n)
for number in prime_number_iterator:
    print(number)

# ---------------------- Generator Example ----------------------
def gen_iter(s: str):
    if type(s) != str:
        raise ValueError('Нужно передать строку')
    if len(s) == 0:
        raise ValueError('Строка не должна быть пустой')
    for i in range(0, len(s), 2):
        yield s[i:i+2]
    yield "Строка закончилась!"

for result in gen_iter('aeoui'):
    print(result)

# ---------------------- MyNumber ----------------------
class MyNumber:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        if isinstance(other, MyNumber):
            return MyNumber(self.value + other.value + 3)
        return NotImplemented

    def __repr__(self):
        return f"MyNumber({self.value})"

num1 = MyNumber(10)
num2 = MyNumber(5)
print(num1 + num2)


