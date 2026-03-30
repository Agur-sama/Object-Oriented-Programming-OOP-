class Smartphone:
    def __init__(self, screen_size=6.1, camera_mp=12):
        self.__screen_size = screen_size
        self.__camera_mp = camera_mp

    def get_screen_size(self):
        return self.__screen_size

    def set_screen_size(self, value):
        if value > 0:
            self.__screen_size = value
        else:
            raise ValueError("должен быть положительным числом")

    def get_camera_mp(self):
        return self.__camera_mp

    def set_camera_mp(self, value):
        if value > 0:
            self.__camera_mp = value
        else:
            raise ValueError("должно быть положительным числом")

    def call(self):
        return "Совершаю звонок с телефона"

    def take_photo(self):
        return f"Делаю фото с камеры {self.__camera_mp}"


class Tablet:
    def __init__(self, stylus_support=True, battery_capacity=8000, speaker_type="stereo"):
        self.__stylus_support = stylus_support
        self.__battery_capacity = battery_capacity
        self.__speaker_type = speaker_type

    def get_stylus_support(self):
        return self.__stylus_support

    def set_stylus_support(self, value):
        self.__stylus_support = bool(value)

    def get_battery_capacity(self):
        return self.__battery_capacity

    def set_battery_capacity(self, value):
        if value > 0:
            self.__battery_capacity = value
        else:
            raise ValueError("должна быть положительной")

    def get_speaker_type(self):
        return self.__speaker_type

    def set_speaker_type(self, value):
        self.__speaker_type = value

    def draw(self):
        if self.__stylus_support:
            return "Рисую с помощью стилуса"
        else:
            return "Рисую пальцем"

    def take_photo(self):
        return "Делаю фото на планшете"

    def play_video(self):
        return f"Воспроизвожу видео через {self.__speaker_type}"


class Ereader:
    def __init__(self, front_light=True, storage_gb=8, page_turn_time=0.5, glare_free=True):
        self.__front_light = front_light
        self.__storage_gb = storage_gb
        self.__page_turn_time = page_turn_time
        self.__glare_free = glare_free

    def get_front_light(self):
        return self.__front_light

    def set_front_light(self, value):
        self.__front_light = bool(value)

    def get_storage_gb(self):
        return self.__storage_gb

    def set_storage_gb(self, value):
        if value > 0:
            self.__storage_gb = value
        else:
            raise ValueError("должен быть положительным числом")

    def get_page_turn_time(self):
        return self.__page_turn_time

    def set_page_turn_time(self, value):
        if value > 0:
            self.__page_turn_time = value
        else:
            raise ValueError("должно быть положительным числом")

    def get_glare_free(self):
        return self.__glare_free

    def set_glare_free(self, value):
        self.__glare_free = bool(value)

    def open_book(self):
        light_status = "с подсветкой" if self.__front_light else "без подсветки"
        return f"Открываю {light_status}"


class MobileDevice(Smartphone, Tablet, Ereader):
    def __init__(self, screen_size=6.1, camera_mp=12, stylus_support=True,
                 battery_capacity=8000, speaker_type="stereo", front_light=True,
                 storage_gb=8, page_turn_time=0.5, glare_free=True):
        Smartphone.__init__(self, screen_size, camera_mp)
        Tablet.__init__(self, stylus_support, battery_capacity, speaker_type)
        Ereader.__init__(self, front_light, storage_gb, page_turn_time, glare_free)

    def use_device(self):
        return [
            self.call(),
            self.take_photo(),
            self.draw(),
            self.play_video(),
            self.open_book()
        ]

    def show_device_info(self):
        return (
            f"Экран: {self.get_screen_size()}"
            f"Камера: {self.get_camera_mp()} "
            f"Поддержка стилуса: {'Да' if self.get_stylus_support() else 'Нет'}"
            f"Батарея: {self.get_battery_capacity()}"
            f"Динамики: {self.get_speaker_type()}"
            f"Подсветка: {'Есть' if self.get_front_light() else 'Нет'}"
            f"Память: {self.get_storage_gb()}"
            f"Время перелистывания: {self.get_page_turn_time()} "
            f"Защита от бликов: {'Есть' if self.get_glare_free() else 'Нет'}"
        )


device = MobileDevice(6.7, 48, True, 10000, "quad", True, 128, 0.3, True)
print(device.show_device_info())
for i, act in enumerate(device.use_device(), 1):
    print(f"{i}. {act}")
device.set_screen_size(7.2)
device.set_camera_mp(64)
device.set_battery_capacity(12000)
print(f"\nОбновленный экран: {device.get_screen_size()}")
print(f"Обновленная камера: {device.get_camera_mp()}")
print(f"Обновленная батарея: {device.get_battery_capacity()}")
