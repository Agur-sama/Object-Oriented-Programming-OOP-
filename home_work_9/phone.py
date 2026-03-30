class Smartphone:
    def __init__(self, screen_size=6.1, camera_mp=12):
        self.__screen_size = screen_size
        self.__camera_mp = camera_mp
    
    @property
    def screen_size(self):
        return self.__screen_size
    
    @screen_size.setter
    def screen_size(self, value):
        if value > 0:
            self.__screen_size = value
        else:
            raise ValueError("должен быть положительным числом")
    
    @property
    def camera_mp(self):
        return self.__camera_mp
    
    @camera_mp.setter
    def camera_mp(self, value):
        if value > 0:
            self.__camera_mp = value
        else:
            raise ValueError("должно быть положительным числом")
    
    def call(self):
        return "Совершаю звонок с телефона"
    
    def take_photo(self):
        return f"Делаю фото с камеры {self.__camera_mp} МП"


class Tablet:
    def __init__(self, stylus_support=True, battery_capacity=8000, speaker_type="stereo"):
        self.__stylus_support = stylus_support
        self.__battery_capacity = battery_capacity
        self.__speaker_type = speaker_type
    
    @property
    def stylus_support(self):
        return self.__stylus_support
    
    @stylus_support.setter
    def stylus_support(self, value):
        self.__stylus_support = bool(value)
    
    @property
    def battery_capacity(self):
        return self.__battery_capacity
    
    @battery_capacity.setter
    def battery_capacity(self, value):
        if value > 0:
            self.__battery_capacity = value
        else:
            raise ValueError("должна быть положительным числом")
    
    @property
    def speaker_type(self):
        return self.__speaker_type
    
    @speaker_type.setter
    def speaker_type(self, value):
        self.__speaker_type = value
    
    def draw(self):
        if self.__stylus_support:
            return "Рисую с помощью стилуса"
        else:
            return "Рисую пальцем"
    
    def take_photo(self):
        return "Делаю фото на планшете"
    
    def play_video(self):
        return f"Воспроизвожу видео через {self.__speaker_type} динамики"


class Ereader:
    def __init__(self, front_light=True, storage_gb=8, page_turn_time=0.5, glare_free=True):
        self.__front_light = front_light
        self.__storage_gb = storage_gb
        self.__page_turn_time = page_turn_time
        self.__glare_free = glare_free
    
    @property
    def front_light(self):
        return self.__front_light
    
    @front_light.setter
    def front_light(self, value):
        self.__front_light = bool(value)
    
    @property
    def storage_gb(self):
        return self.__storage_gb
    
    @storage_gb.setter
    def storage_gb(self, value):
        if value > 0:
            self.__storage_gb = value
        else:
            raise ValueError("Объем памяти должен быть положительным числом")
    
    @property
    def page_turn_time(self):
        return self.__page_turn_time
    
    @page_turn_time.setter
    def page_turn_time(self, value):
        if value > 0:
            self.__page_turn_time = value
        else:
            raise ValueError("Время перелистывания должно быть положительным числом")
    
    @property
    def glare_free(self):
        return self.__glare_free
    
    @glare_free.setter
    def glare_free(self, value):
        self.__glare_free = bool(value)
    
    def open_book(self):
        light_status = "с подсветкой" if self.__front_light else "без подсветки"
        return f"Открываю книгу {light_status}"


class MobileDevice(Smartphone, Tablet, Ereader):
    def __init__(self, screen_size=6.1, camera_mp=12, stylus_support=True, 
                 battery_capacity=8000, speaker_type="stereo", front_light=True, 
                 storage_gb=8, page_turn_time=0.5, glare_free=True):
        
        Smartphone.__init__(self, screen_size, camera_mp)
        Tablet.__init__(self, stylus_support, battery_capacity, speaker_type)
        Ereader.__init__(self, front_light, storage_gb, page_turn_time, glare_free)
    
    def use_device(self):
        actions = []
        
        actions.append(self.call())
        actions.append(self.take_photo())
        
        actions.append(self.draw())
        actions.append(self.play_video())
        
        actions.append(self.open_book())
        
        return actions
    
    def show_device_info(self):
        info = []
        info.append("=== ИНФОРМАЦИЯ О УСТРОЙСТВЕ ===")
        info.append(f"Экран: {self.screen_size} дюймов")
        info.append(f"Камера: {self.camera_mp} МП")
        info.append(f"Поддержка стилуса: {'Да' if self.stylus_support else 'Нет'}")
        info.append(f"Батарея: {self.battery_capacity} мАч")
        info.append(f"Динамики: {self.speaker_type}")
        info.append(f"Подсветка: {'Есть' if self.front_light else 'Нет'}")
        info.append(f"Память: {self.storage_gb} ГБ")
        info.append(f"Время перелистывания: {self.page_turn_time} сек")
        info.append(f"Защита от бликов: {'Есть' if self.glare_free else 'Нет'}")
        
        return "\n".join(info)


if __name__ == "__main__":
    device = MobileDevice(
        screen_size=6.7,
        camera_mp=48,
        stylus_support=True,
        battery_capacity=10000,
        speaker_type="quad",
        front_light=True,
        storage_gb=128,
        page_turn_time=0.3,
        glare_free=True
    )
    
    print(device.show_device_info())
    
   
    
    actions = device.use_device()
    for i, action in enumerate(actions, 1):
        print(f"{i}. {action}")
    



    
    device.screen_size = 7.2
    device.camera_mp = 64
    device.battery_capacity = 12000
    
    print(f"Обновленный размер экрана: {device.screen_size}")
    print(f"Обновленная камера: {device.camera_mp}")
    print(f"Обновленная батарея: {device.battery_capacity}")