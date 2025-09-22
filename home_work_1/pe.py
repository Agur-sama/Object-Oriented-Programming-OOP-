# class RemontnayaZona:
#     def __init__(self, name):
#         self.__name = name
#         self.__transport_v_remonte = []

#     def postavit_transport(self, transport):
#         self.__transport_v_remonte.append(transport)

#     def zavershit_remont(self, transport):
#         if transport in self.__transport_v_remonte:
#             self.__transport_v_remonte.remove(transport)

#     def poluchit_info_o_transporte(self):
#         return [t.get_info() for t in self.__transport_v_remonte]

#     def get_nazvanie(self):
#         return self.__name


# pe.py
class RepairZone:
    def __init__(self, name):
        self.__name = name
        self.__vehicles_in_repair = []
    
    def add_vehicle(self, vehicle):
        self.__vehicles_in_repair.append(vehicle)
    
    def complete_repair(self, vehicle):
        if vehicle in self.__vehicles_in_repair:
            self.__vehicles_in_repair.remove(vehicle)
    
    def get_vehicle_info(self):
        return [v.get_info() for v in self.__vehicles_in_repair]
    
    def get_name(self):
        return self.__name