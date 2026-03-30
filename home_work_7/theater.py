class TheaterStaff:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and value.strip():
            self.__name = value
        else:
            print("должно быть непустой строкой")

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self.__salary = value
        else:
            print("не может быть отрицательной")

    def giveRaise(self, percent):
        if percent > 0:
            self.__salary += self.__salary * (percent / 100)
            print(f"{self.__name} получил(а) повышение. Новая зарплата: {self.__salary:.2f}")
        else:
            print("Ошибка: процент")

    def work(self):
        print(f"{self.__name} работает в театре.")

    def __repr__(self):
        return f"TheaterStaff(name='{self.__name}', salary={self.__salary})"


class Actor(TheaterStaff):
    def __init__(self, name):
        super().__init__(name, salary=50000)

    def work(self):
        print(f"Актёр {self.name} играет на сцене.")


class Stagehand(TheaterStaff):
    def __init__(self, name):
        super().__init__(name, salary=35000)

    def work(self):
        print(f"Рабочий сцены {self.name}")


class LightBot(Stagehand):
    def __init__(self, name):
        super().__init__(name)
        self.salary = 25000

    def work(self):
        print(f"Робот {self.name} управляет освещением на сцене.")


actor = Actor("Иван Петров")
stagehand = Stagehand("Сергей Кузнецов")
lightb = LightBot("LightBot-3000")

actor.work()
stagehand.work()
lightb.work()

lightb.giveRaise(10)
print(lightb)
