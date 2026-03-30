class FaceUnlock:    
    def __init__(self):
        self.__face_data = None
        self.__attempts = 0
        self.__max_attempts = 3
        self.__is_unlocked = False
    
    def scan_face(self):
        print("Лицо отсканировано")
        self.__face_data = "scanned_face_data"
        return True
    
    def unlock_device(self):
        if self.__face_data and self.__attempts < self.__max_attempts:
            self.__is_unlocked = True
            print("Устройство разблокировано.")
            return True
        else:
            self.handle_failure()
            return False
    
    def handle_failure(self):
        self.__attempts += 1
        if self.__attempts >= self.__max_attempts:
            print("Слишком много неудачных попыток. Попробуйте позже.")
        else:
            print(f"Неудачная попытка распознавания. Осталось попыток: {self.__max_attempts - self.__attempts}")
    
    def reset_attempts(self):
        self.__attempts = 0
    
    def get_attempts(self):
        return self.__max_attempts - self.__attempts
    
    def is_unlocked(self):
        return self.__is_unlocked


class StylusManager:
    
    def __init__(self):
        self.__is_connected = False
        self.__is_calibrated = False
        self.__palm_rejection_enabled = False
        self.__sensitivity_level = 5
    
    def detect_stylus(self):
        self.__is_connected = True
        print("Стилус обнаружен.")
        return self.__is_connected
    
    def calibrate_pen(self):
        if self.__is_connected:
            self.__is_calibrated = True
            self.__sensitivity_level = 8
            print("Калибровка завершена.")
            return True
        else:
            print("Стилус не обнаружен. Калибровка невозможна.")
            return False
    
    def enable_palm_rejection(self):
        self.__palm_rejection_enabled = True
        print("Отклонение ладони включено.")
        return self.__palm_rejection_enabled
    
    def get_sensitivity_level(self):
        return self.__sensitivity_level
    
    def is_connected(self):
        return self.__is_connected
    
    def is_calibrated(self):
        return self.__is_calibrated
    
    def is_palm_rejection_enabled(self):

        return self.__palm_rejection_enabled


class Smartphone:
    def __init__(self):
        self.__screen_size = "6.1\""
    
    def make_call(self):

        print("Звонок совершён")
    
    def take_photo(self):

        print("Фото сделано")
    
    def get_screen_size(self):

        return self.__screen_size


class Tablet:
    
    def __init__(self):
        self.__screen_size = "10.9\""
        self.__stylus_manager = StylusManager()
    
    def start_drawing(self):
        print("Рисование начато")
    
    def get_screen_size(self):
        return self.__screen_size
    
    def get_stylus_manager(self):
        return self.__stylus_manager


class Ereader:

    
    def __init__(self):
        self.__screen_size = "6.8\""
        self.__front_light = True
    
    def open_book(self):

        print("Книга открыта")
    
    def get_screen_size(self):

        return self.__screen_size
    
    def has_front_light(self):

        return self.__front_light


class MobileDevice(Smartphone, Tablet, Ereader, FaceUnlock):
    
    def __init__(self):
        Smartphone.__init__(self)
        Tablet.__init__(self)
        Ereader.__init__(self)
        FaceUnlock.__init__(self)
        self.__screen_size = "6.5\""
        self.__stylus_support = True
        self.__front_light = True
    
    def play_video(self):
        print("Видео воспроизведено")
    
    def display_specs(self):
        specs = f"Screen size: {self.__screen_size}, Stylus support: {'Yes' if self.__stylus_support else 'No'}, Front light: {'Yes' if self.__front_light else 'No'}"
        print(specs)
    
    def full_demonstration(self):
        stylus_mgr = self.get_stylus_manager()
        stylus_mgr.detect_stylus()
        stylus_mgr.calibrate_pen()
        stylus_mgr.enable_palm_rejection()
        self.scan_face()
        self.unlock_device()
        self.make_call()
        self.take_photo()
        self.start_drawing()
        self.open_book()
        self.play_video()
        self.display_specs()

if __name__ == "__main__":
    mobile_device = MobileDevice()
    mobile_device.full_demonstration()
    print("Демонстрация FaceUnlock:")
    face = FaceUnlock()
    face.scan_face()
    face.unlock_device()
    print("Демонстрация StylusManager:")
    stylus = StylusManager()
    stylus.detect_stylus()
    stylus.calibrate_pen()
    stylus.enable_palm_rejection()