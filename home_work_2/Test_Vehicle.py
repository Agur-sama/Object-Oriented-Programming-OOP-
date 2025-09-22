from Vehicle import Vehicle
from datetime import date



vehicle1 = Vehicle("Toyota", "Camry", date(2015, 5, 1))
vehicle2 = Vehicle("BMW", "X5", date(2018, 3, 10))
vehicle3 = Vehicle("Honda", "Civic", date(2020, 11, 15))

print("Транспорт 1:")
print("Марка:", vehicle1.get_brand())
print("Модель:", vehicle1.get_model())
print("Дата производства:", vehicle1.get_manufacture_date())
print("Возраст:", vehicle1.vehicle_age())
print()

print("Транспорт 2:")
print("Марка:", vehicle2.get_brand())
print("Модель:", vehicle2.get_model())
print("Дата производства:", vehicle2.get_manufacture_date())
print("Возраст:", vehicle2.vehicle_age())
print()

print("Транспорт 3:")
print("Марка:", vehicle3.get_brand())
print("Модель:", vehicle3.get_model())
print("Дата производства:", vehicle3.get_manufacture_date())
print("Возраст:", vehicle3.vehicle_age())
print()

print("=" * 30)
print("Краткая информация о всех транспортных средствах:")
print("=" * 30)

vehicles = [vehicle1, vehicle2, vehicle3]
for i, vehicle in enumerate(vehicles, 1):
    print(f"Транспорт {i}:")
    print(vehicle)
    print()
