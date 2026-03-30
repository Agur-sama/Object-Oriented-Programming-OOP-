from wall import Room
from wall import WallShowcase

def test_rooms():
    print("=== Тестовые комнаты ===")

    room1 = Room(4.0, 5.0, 2.8)
    print("\nКомната 1:")
    print(room1)
    print(f"Площадь под облицовку: {room1.get_area_to_cover():.2f} м²")

    room2 = Room(3.5, 4.2, 2.7)
    room2.add_showcase(WallShowcase(1.2, 1.0))
    print("\nКомната 2:")
    print(room2)
    print(f"Площадь под облицовку: {room2.get_area_to_cover():.2f} м²")

    room3 = Room(6.0, 7.0, 3.0)
    room3.add_showcase(WallShowcase(1.0, 1.5))
    room3.add_showcase(WallShowcase(2.0, 1.0))
    room3.add_showcase(WallShowcase(0.8, 0.6))
    print("\nКомната 3:")
    print(room3)
    print(f"Площадь под облицовку: {room3.get_area_to_cover():.2f} м²")


def main():
    print("=== Расчёт площади стен и количества плитки ===")

    try:
        width = float(input("Введите ширину комнаты (м): "))
        length = float(input("Введите длину комнаты (м): "))
        height = float(input("Введите высоту комнаты (м): "))
        tile_w = float(input("Введите ширину плитки (м): "))
        tile_h = float(input("Введите высоту плитки (м): "))

        room = Room(width, length, height)

        # Предложим добавить витрины
        while True:
            add = input("Добавить настенную витрину? (да/нет): ").strip().lower()
            if add == "нет":
                break
            elif add == "да":
                try:
                    w = float(input("  Ширина витрины (м): "))
                    h = float(input("  Высота витрины (м): "))
                    room.add_showcase(WallShowcase(w, h))
                except ValueError as e:
                    print(f"Ошибка: {e}")
            else:
                print("Введите 'да' или 'нет'.")

        print("\n--- Результат ---")
        print(room)
        area = room.get_area_to_cover()
        tiles = room.get_tiles_count(tile_w, tile_h)
        print(f"Площадь под облицовку: {area:.2f} м²")
        print(f"Необходимое количество плиток: {tiles} шт.")

    except ValueError as e:
        print(f"Ошибка ввода: {e}")


if __name__ == "__main__":
    test_rooms()
    print("\n" + "=" * 40 + "\n")
    main()