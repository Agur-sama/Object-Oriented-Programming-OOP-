

# class CentrTehobsluzhivaniya:
#     def __init__(self, nazvanie):
#         self.__nazvanie = nazvanie
#         self.__zony = []
#         self.__zapchasti = {} 
#         self.__mekaniki = []

#     def dobavit_zonu(self, zona):
#         self.__zony.append(zona)

#     def udalit_zonu(self, zona):
#         if zona in self.__zony:
#             self.__zony.remove(zona)

#     def zakupit_zapchast(self, zapchast):
#         """Добавить или пополнить запчасть"""
#         nazvanie = zapchast._Zapchast__nazvanie 
#         if nazvanie in self.__zapchasti:
#             self.__zapchasti[nazvanie].uvellichit(zapchast.poluchit_ostatok())
#         else:
#             self.__zapchasti[nazvanie] = zapchast

#     def udalit_zapchast(self, nazvanie, kol=0):
#         """Удалить или уменьшить количество запчастей"""
#         if nazvanie in self.__zapchasti:
#             if kol == 0:  
#                 del self.__zapchasti[nazvanie]
#             else:
#                 self.__zapchasti[nazvanie].umenshit(kol)
#                 if self.__zapchasti[nazvanie].poluchit_ostatok() == 0:
#                     del self.__zapchasti[nazvanie]

#     def nayat_mekanika(self, mekanik):
#         self.__mekaniki.append(mekanik)

#     def uvolit_mekanika(self, mekanik):
#         if mekanik in self.__mekaniki:
#             self.__mekaniki.remove(mekanik)
#     def pokazat_info(self):
#         return {
#             "Центр": self.__nazvanie,
#             "Зоны": [z.get_nazvanie() for z in self.__zony],
#             "Запчасти": [z.get_info() for z in self.__zapchasti.values()],
#             "Механики": [m.get_info() for m in self.__mekaniki]
#         }

# pe_4.py
class ServiceCenter:
    def __init__(self, name):
        self.__name = name
        self.__zones = []
        self.__spare_parts = {}
        self.__mechanics = []
    
    def add_zone(self, zone):
        self.__zones.append(zone)
    
    def remove_zone(self, zone):
        if zone in self.__zones:
            self.__zones.remove(zone)
    
    def purchase_spare_part(self, spare_part):
        name = spare_part._SparePart__name
        if name in self.__spare_parts:
            self.__spare_parts[name].increase(spare_part.get_balance())
        else:
            self.__spare_parts[name] = spare_part
    
    def remove_spare_part(self, name, amount=0):
        if name in self.__spare_parts:
            if amount == 0:
                del self.__spare_parts[name]
            else:
                self.__spare_parts[name].decrease(amount)
                if self.__spare_parts[name].get_balance() == 0:
                    del self.__spare_parts[name]
    
    def hire_mechanic(self, mechanic):
        self.__mechanics.append(mechanic)
    
    def fire_mechanic(self, mechanic):
        if mechanic in self.__mechanics:
            self.__mechanics.remove(mechanic)
    
    def show_info(self):
        return {
            "Center": self.__name,
            "Zones": [z.get_name() for z in self.__zones],
            "Spare parts": [z.get_info() for z in self.__spare_parts.values()],
            "Mechanics": [m.get_info() for m in self.__mechanics]
        }