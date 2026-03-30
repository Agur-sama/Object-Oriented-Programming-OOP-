class Tractor:
    def __init__(self, max_speed, capacity, fuel_tank, engine_oil_capacity, luggage_spaces):
        self.__max_speed = max_speed
        self.__capacity = capacity
        self.__fuel_tank = fuel_tank
        self.__engine_oil_capacity = engine_oil_capacity
        self.__luggage_spaces = luggage_spaces
        self.__speed = 0
        self.__distance = 0
        self.__passengers = []
        self.__empty_seats = capacity
        self.__seats_occupied = 0
        self.__fuel = 0
        self.__engine_oil = 0
        self.__luggage = []

    def get_speed(self): return self.__speed
    def set_speed(self, value):
        if 0 <= value <= self.__max_speed: self.__speed = value
        else: raise ValueError("Недопустимая скорость")
    speed = property(get_speed, set_speed)

    def get_distance(self): return self.__distance
    def set_distance(self, value):
        if value >= 0: self.__distance = value
        else: raise ValueError("не может быть отрицательным")
    distance = property(get_distance, set_distance)

    def get_passengers(self): return self.__passengers
    def set_passengers(self, value):
        if len(value) <= self.__capacity:
            self.__passengers = value
            self.__seats_occupied = len(value)
            self.__empty_seats = self.__capacity - len(value)
        else: raise ValueError("много пассажиров")
    passengers = property(get_passengers, set_passengers)

    def get_empty_seats(self): return self.__empty_seats
    def set_empty_seats(self, value):
        if 0 <= value <= self.__capacity: self.__empty_seats = value
        else: raise ValueError("неверное количество мест")
    empty_seats = property(get_empty_seats, set_empty_seats)

    def get_seats_occupied(self): return self.__seats_occupied
    def set_seats_occupied(self, value):
        if 0 <= value <= self.__capacity: self.__seats_occupied = value
        else: raise ValueError("неверное количество мест")
    seats_occupied = property(get_seats_occupied, set_seats_occupied)

    def get_fuel(self): return self.__fuel
    def set_fuel(self, value):
        if 0 <= value <= self.__fuel_tank: self.__fuel = value
        else: raise ValueError("неверное количество топлива")
    fuel = property(get_fuel, set_fuel)

    def get_engine_oil(self): return self.__engine_oil
    def set_engine_oil(self, value):
        if 0 <= value <= self.__engine_oil_capacity: self.__engine_oil = value
        else: raise ValueError("неверное количество масла")
    engine_oil = property(get_engine_oil, set_engine_oil)

    def get_luggage(self): return self.__luggage
    def set_luggage(self, value):
        if len(value) <= self.__luggage_spaces: self.__luggage = value
        else: raise ValueError("много багажа")
    luggage = property(get_luggage, set_luggage)

    def get_max_speed(self): return self.__max_speed
    def get_capacity(self): return self.__capacity
    def get_fuel_tank(self): return self.__fuel_tank
    def get_engine_oil_capacity(self): return self.__engine_oil_capacity
    def get_luggage_spaces(self): return self.__luggage_spaces

    def show_info(self):
        print(f"Скорость {self.__speed} Пробег {self.__distance} Топливо {self.__fuel}/{self.__fuel_tank}")
        print(f"Масло {self.__engine_oil}/{self.__engine_oil_capacity}, Пассажиров: {self.__seats_occupied}/{self.__capacity}")
        print(f"Свободно мест {self.__empty_seats}, Багаж {len(self.__luggage)}/{self.__luggage_spaces}")
        print(f"Список пассажиров {self.__passengers}")
        print(f"Список багажа {self.__luggage}\n")


mytractor1 = Tractor(40, 3, 60, 5, 4)
mytractor1.speed = 25
mytractor1.passengers = ["Иван", "Петр"]
mytractor1.fuel = 30
mytractor1.engine_oil = 3
mytractor1.luggage = ["ящик", "мешок"]
mytractor1.show_info()

mytractor2 = Tractor(50, 4, 70, 6, 5)
mytractor2.speed = 40
mytractor2.passengers = ["Анна", "Олег", "Дмитрий"]
mytractor2.fuel = 50
mytractor2.engine_oil = 4
mytractor2.show_info()

mytractor3 = Tractor(45, 2, 55, 4, 3)
mytractor3.speed = 30
mytractor3.passengers = ["Владимир"]
mytractor3.fuel = 20
mytractor3.luggage = ["коробка"]
mytractor3.show_info()


class Tractor2:
    def __init__(self, max_speed, capacity, fuel_tank, engine_oil_capacity, luggage_spaces):
        self.__max_speed = max_speed
        self.__capacity = capacity
        self.__fuel_tank = fuel_tank
        self.__engine_oil_capacity = engine_oil_capacity
        self.__luggage_spaces = luggage_spaces
        self.__speed = 0
        self.__distance = 0
        self.__passengers = []
        self.__empty_seats = capacity
        self.__seats_occupied = 0
        self.__fuel = 0
        self.__engine_oil = 0
        self.__luggage = []

    @property
    def speed(self): return self.__speed
    @speed.setter
    def speed(self, value):
        if 0 <= value <= self.__max_speed: self.__speed = value
        else: raise ValueError("недопустимая скорость")

    @property
    def passengers(self): return self.__passengers
    @passengers.setter
    def passengers(self, value):
        if len(value) <= self.__capacity:
            self.__passengers = value
            self.__seats_occupied = len(value)
            self.__empty_seats = self.__capacity - len(value)
        else: raise ValueError("много пассажиров")

    @property
    def fuel(self): return self.__fuel
    @fuel.setter
    def fuel(self, value):
        if 0 <= value <= self.__fuel_tank: self.__fuel = value
        else: raise ValueError("неверное количество топлива")

    @property
    def engine_oil(self): return self.__engine_oil
    @engine_oil.setter
    def engine_oil(self, value):
        if 0 <= value <= self.__engine_oil_capacity: self.__engine_oil = value
        else: raise ValueError("неверное количество масла")

    @property
    def luggage(self): return self.__luggage
    @luggage.setter
    def luggage(self, value):
        if len(value) <= self.__luggage_spaces: self.__luggage = value
        else: raise ValueError("много багажа")

    def show_info(self):
        print(f"Скорость {self.__speed} Топливо {self.__fuel} Масло {self.__engine_oil}")
        print(f"Пассажиров {len(self.__passengers)}/{self.__capacity} Багаж {len(self.__luggage)}/{self.__luggage_spaces}")
        print(f"Пассажиры {self.__passengers}")
        print(f"Багаж {self.__luggage}\n")


t1 = Tractor2(40, 3, 60, 5, 4)
t1.speed = 25
t1.passengers = ["Иван", "Петр"]
t1.fuel = 30
t1.engine_oil = 3
t1.luggage = ["ящик"]
t1.show_info()

t2 = Tractor2(50, 4, 70, 6, 5)
t2.speed = 45
t2.passengers = ["Анна", "Олег"]
t2.fuel = 60
t2.show_info()


from accessify import private

class Tractor3:
    @private
    def __max_speed(): return None
    @private
    def __capacity(): return None
    @private
    def __fuel_tank(): return None
    @private
    def __engine_oil_capacity(): return None
    @private
    def __luggage_spaces(): return None

    def __init__(self, max_speed, capacity, fuel_tank, engine_oil_capacity, luggage_spaces):
        self.__max_speed = max_speed
        self.__capacity = capacity
        self.__fuel_tank = fuel_tank
        self.__engine_oil_capacity = engine_oil_capacity
        self.__luggage_spaces = luggage_spaces
        self.__speed = 0
        self.__fuel = 0
        self.__engine_oil = 0
        self.__passengers = []
        self.__luggage = []

    def get_speed(self): return self.__speed
    def set_speed(self, value):
        if 0 <= value <= self.__max_speed: self.__speed = value
        else: raise ValueError("недопустимая скорость")

    def get_fuel(self): return self.__fuel
    def set_fuel(self, value):
        if 0 <= value <= self.__fuel_tank: self.__fuel = value
        else: raise ValueError("неверное количество")

    def get_passengers(self): return self.__passengers
    def set_passengers(self, value):
        if len(value) <= self.__capacity: self.__passengers = value
        else: raise ValueError("много пассажиров")

    def get_luggage(self): return self.__luggage
    def set_luggage(self, value):
        if len(value) <= self.__luggage_spaces: self.__luggage = value
        else: raise ValueError("много багажа")

    def show_info(self):
        print(f"Скорость {self.__speed} Топливо {self.__fuel}")
        print(f"Пассажиров {len(self.__passengers)} Багаж {len(self.__luggage)}\n")


t3 = Tractor3(45, 2, 60, 5, 3)
t3.set_speed(30)
t3.set_passengers(["Иван"])
t3.set_fuel(40)
t3.set_luggage(["ящик", "мешок"])
t3.show_info()
