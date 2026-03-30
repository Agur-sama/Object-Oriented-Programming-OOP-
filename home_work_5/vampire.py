from random import randint


class Vampire:
    def __init__(self, name: str = "Неизвестный вампир", health: int = 100) -> None:
        self.__name = name
        self.__health = health

    def set_name(self, name: str) -> None:
        self.__name = name

    def get_name(self) -> str:
        return self.__name

    def get_health(self) -> int:
        return self.__health

    def is_alive(self) -> bool:
        return self.__health > 0

    def drain(self) -> int:
        return randint(10, 30)

    def take_damage(self, damage: int) -> None:
        self.__health = max(0, self.__health - damage)

    def __str__(self):
        return f"{self.__name} (здоровье: {self.__health})"


class VampireDuel:

    def __init__(self, vamp1: Vampire, vamp2: Vampire) -> None:
        self.__vamp1 = vamp1
        self.__vamp2 = vamp2
        self.__winner: Vampire | None = None

    def night_fight(self) -> None:
        print(f"схватка между {self.__vamp1.get_name()} и {self.__vamp2.get_name()}")
        round_num = 1
        while self.__vamp1.is_alive() and self.__vamp2.is_alive():
            print(f"Раунд {round_num}")

            damage1 = self.__vamp1.drain()
            self.__vamp2.take_damage(damage1)
            print(f"{self.__vamp1.get_name()} высасывает {damage1} жизней у {self.__vamp2.get_name()}.")
            if not self.__vamp2.is_alive():
                break
            damage2 = self.__vamp2.drain()
            self.__vamp1.take_damage(damage2)
            print(f"{self.__vamp2.get_name()} высасывает {damage2} жизней у {self.__vamp1.get_name()}.")

            print(f"Состояние: {self.__vamp1} | {self.__vamp2}\n")

            round_num += 1
        if self.__vamp1.is_alive() and not self.__vamp2.is_alive():
            self.__winner = self.__vamp1
        elif self.__vamp2.is_alive() and not self.__vamp1.is_alive():
            self.__winner = self.__vamp2
        else:
            self.__winner = None 
    def howl_at_moon(self) -> None:
        print("Итоги сражения:")
        if self.__winner is None:
            print("Ничья")
        else:
            print(f"Победитель: {self.__winner.get_name()}! Остаток здоровья: {self.__winner.get_health()}")
