import math


class WallShowcase:
    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("отрицательное число")
        self.__width = width
        self.__height = height

    def get_area(self) -> float:
        return self.__width * self.__height

    def __str__(self):
        return f"Витрина {self.__width}{self.__height} м (площадь: {self.get_area():.2f} м²)"


class Room:
    def __init__(self, width: float, length: float, height: float) -> None:
        if width <= 0 or length <= 0 or height <= 0:
            raise ValueError("отрицательное число")
        self.__width = width
        self.__length = length
        self.__height = height
        self.__showcases: list[WallShowcase] = []
    def add_showcase(self, sc: WallShowcase) -> None:
        if not isinstance(sc, WallShowcase):
            raise TypeError("только объекты класса WallShowcase")
        self.__showcases.append(sc)

    def get_area_to_cover(self) -> float:
        wall_area = 2 * self.__height * (self.__width + self.__length)
        showcase_area = sum(sc.get_area() for sc in self.__showcases)
        result = max(0, wall_area - showcase_area)
        return result

    def get_tiles_count(self, tile_width: float, tile_height: float) -> int:
        if tile_width <= 0 or tile_height <= 0:
            raise ValueError("отрицательное число")
        tile_area = tile_width * tile_height
        area_to_cover = self.get_area_to_cover()
        return math.ceil(area_to_cover / tile_area)

    def __str__(self):
        info = (
            f"Комната {self.__width}{self.__length}{self.__height}\n"
            f"Количество витрин: {len(self.__showcases)}"
        )
        if self.__showcases:
            for i, sc in enumerate(self.__showcases, 1):
                info += f"\n  {i}. {sc}"
        return info