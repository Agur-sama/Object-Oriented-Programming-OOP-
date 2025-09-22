class EnergyConventer:
    def __init__(self,joules):
        self.__joules = joules
    def to_calories(self):
        return self.__joules / 4.184
    def to_kwh(self):
        return self.__joules / (3.6 * 10 ** 6)
    
