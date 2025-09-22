# from pe import RemontnayaZona
# from pe_1 import TransportnoeSredstvo
# from pe_2 import Zapchast
# from pe_3 import Mekanik
# from pe_4 import CentrTehobsluzhivaniya

# def test_all():
#     # 1. Создаём транспорт и ремонтную зону
#     bus = TransportnoeSredstvo("Автобус", "А123ВС")
#     zona = RemontnayaZona("Зона автобусов")
 
#     zona.postavit_transport(bus)
#     print("Транспорт в ремонте:", zona.poluchit_info_o_transporte())

#     zona.zavershit_remont(bus)
#     print("После ремонта:", zona.poluchit_info_o_transporte())

#     # 2. Работаем с запчастями
#     koleso = Zapchast("Колесо", 5)
#     print(koleso.get_info())  # Колесо : 5 шт
#     koleso.umenshit(2)
#     print("Остаток колес:", koleso.poluchit_ostatok())

#     # 3. Механик
#     mekanik = Mekanik(1, "Иванов И.И.", "слесарь")
#     mekanik.zakrepit_zonu(zona)
#     print("Механик:", mekanik.get_info())

#     # 4. Центр техобслуживанияф
#     cto = CentrTehobsluzhivaniya("ЦТО №1")
#     cto.dobavit_zonu(zona)
#     cto.zakupit_zapchast(koleso)
#     cto.nayat_mekanika(mekanik)

#     print("Инфо о центре:")
#     print(cto.pokazat_info())

# if __name__ == "__main__":
#     test_all()


# ss.py
from pe import RepairZone
from pe_1 import Vehicle
from pe_2 import SparePart
from pe_3 import Mechanic
from pe_4 import ServiceCenter

def test_all():
    bus = Vehicle("Bus", "A123BC")
    zone = RepairZone("Bus zone")
 
    zone.add_vehicle(bus)
    print("Vehicles in repair:", zone.get_vehicle_info())

    zone.complete_repair(bus)
    print("After repair:", zone.get_vehicle_info())

    # 2. Work with spare parts
    wheel = SparePart("Wheel", 5)
    print(wheel.get_info())  
    wheel.decrease(2)
    print("Wheel balance:", wheel.get_balance())

    # 3. Mechanic
    mechanic = Mechanic(1, "Ivanov I.I.", "locksmith")
    mechanic.assign_zone(zone)
    print("Mechanic:", mechanic.get_info())

    # 4. Service center
    service_center = ServiceCenter("Service Center #1")
    service_center.add_zone(zone)
    service_center.purchase_spare_part(wheel)
    service_center.hire_mechanic(mechanic)

    print("Center info:")
    print(service_center.show_info())

if __name__ == "__main__":
    test_all()