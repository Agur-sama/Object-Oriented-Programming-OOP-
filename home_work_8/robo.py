class Robot():
    def __init__(self, model, type, battery_life):
        self.__model = model 
        self.__type = type
        self.__battery_life = battery_life

    def getmode(self):
        return self.__type
    def getbattery(self):
        return self.__battery_life
    def gettype(self):
        return self.__type
    
    def setmod(self,name):
        self.__model = name
    def settype(self,non):
        self.__type = non
    def set_battery_life(self, battery_life):
        if battery_life >= 0:
            self.__battery_life = battery_life
        else:
            print("не может быть отрицательным")

    def recharge(self, value):
        if value >= 0: self.__battery_life += value
        else: raise ValueError('не может отрицательным быть')
    
    def get_type_initial(self): 
        return self.__type[0] if self.__type else ''
    def __repr__(self):
        return f"Robot(model='{self.__model}', type='{self.__type}', battery_life={self.__battery_life})"
    

class ServiceRobot(Robot):
    
    def __init__(self, model, type, battery_life):
        super().__init__(model, type, battery_life)
        
    def recharge(self, value):
        return super().recharge(value + 0.5)

