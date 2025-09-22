# class Mekanik:
#     def __init__(self, id_, fio, kvalifikacia):
#         self.__id = id_
#         self.__fio = fio
#         self.__kvalifikacia = kvalifikacia
#         self.__zony = []

#     def zakrepit_zonu(self, zona):
#         self.__zony.append(zona)

#     def otkrepit_zonu(self, zona):
#         if zona in self.__zony:
#             self.__zony.remove(zona)

#     def get_info(self):
#         return f"{self.__id}, {self.__fio}, {self.__kvalifikacia}"


# pe_3.py
class Mechanic:
    def __init__(self, id_, full_name, qualification):
        self.__id = id_
        self.__full_name = full_name
        self.__qualification = qualification
        self.__zones = []
    
    def assign_zone(self, zone):
        self.__zones.append(zone)
    
    def unassign_zone(self, zone):
        if zone in self.__zones:
            self.__zones.remove(zone)
    
    def get_info(self):
        return f"{self.__id}, {self.__full_name}, {self.__qualification}"