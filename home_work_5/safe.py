import random

class Safe:
    NumList: list[str] = [f"Сейф_{i}" for i in range(1, 15)]
    MasList: list[str] = ["Документы", "Драгоценности", "Деньги", "Антиквариат"]

    def __init__(self) -> None:
        self.__num = random.choice(Safe.NumList)        
        self.__content = random.choice(Safe.MasList)    
    def get_num(self) -> str:
        return self.__num
    def get_content(self) -> str:
        return self.__content
    def __str__(self) -> str:
        return f"{self.__num}: {self.__content}"


class VaultTrain:
    def __init__(self) -> None:
        self.__train: list[Safe] = [Safe() for _ in range(56)]  
    def shuffle(self) -> None:
        random.shuffle(self.__train)
    def get(self, i: int) -> Safe:
        if 0 <= i < len(self.__train):
            return self.__train[i]
        else:
            raise IndexError("Вне диапазона")
    def size(self) -> int:
        return len(self.__train)



