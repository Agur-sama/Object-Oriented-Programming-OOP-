class MobileAcceleration:
    
    def __init__(self, C, P_max, eta=0.93):
        self._C = C
        self._P_max = P_max
        self._eta = eta
    
    def _calculate_P_eff(self, k):
        return self._P_max * k * self._eta
    
    def calculate_boot_time(self, delta_V=1.0, k=0.29):
        P_eff = self._calculate_P_eff(k)
        t = (self._C * (delta_V ** 2)) / (2 * P_eff)
        return t
    
    def calculate_app_launch_time(self, V1=0.6, V2=1.0, k=0.59):
        P_eff = self._calculate_P_eff(k)
        t = (self._C * (V2 ** 2 - V1 ** 2)) / (2 * P_eff)
        return t
    
    def get_C(self):
        return self._C
    
    def get_P_max(self):
        return self._P_max
    
    def get_eta(self):
        return self._eta
    
    def set_C(self, C):
        self._C = C
    
    def set_P_max(self, P_max):
        self._P_max = P_max
    
    def set_eta(self, eta):
        self._eta = eta


class MobileDevice(MobileAcceleration):
    
    def __init__(self, device_type, C, P_max):
        super().__init__(C, P_max)
        self._device_type = device_type
        self._stages = [
            (0.6, 0.7, 0.59),
            (0.7, 0.8, 0.66),
            (0.8, 0.9, 0.73),
            (0.9, 1.0, 0.80)
        ]
    
    def get_device_type(self):
        return self._device_type
    
    def set_device_type(self, device_type):
        self._device_type = device_type
    
    def get_stages(self):
        return self._stages
    
    def set_stages(self, stages):
        self._stages = stages
    
    def print_boot_times(self):
        boot_time = self.calculate_boot_time()
        app_time = self.calculate_app_launch_time()
        
        print(f"{self._device_type}:")
        print(f"  Время загрузки ОС: {boot_time:.4f} с")
        print(f"  Время запуска приложения: {app_time:.4f} с")

    def calculate_staged_app_launch(self):
        total_time = 0
        
        print(f"{self._device_type} запуск")
        
        for V1, V2, k in self._stages:
            stage_time = self.calculate_app_launch_time(V1, V2, k)
            total_time += stage_time
            print(f"  Уровень {V1}-{V2} (k={k}): {stage_time:.4f} с")
        
        print(f"  Общее время: {total_time:.4f} с")
        print()
        
        return total_time


smartphone = MobileDevice("Smartphone", 0.018, 5.0)
tablet = MobileDevice("Tablet", 0.025, 8.0)
ereader = MobileDevice("Ereader", 0.008, 1.5)
smartphone.print_boot_times()
tablet.print_boot_times()
ereader.print_boot_times()

smartphone.calculate_staged_app_launch()
tablet.calculate_staged_app_launch()
ereader.calculate_staged_app_launch()