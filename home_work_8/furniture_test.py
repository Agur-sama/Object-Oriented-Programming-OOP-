from furniture import Furniture, Chair, Table
furniture1 = Furniture("Дерево", "Коричневый", 5000, 15, 100, 25)
chair1 = Chair("Металл", "Черный", 2500)
table1 = Table("Стекло", "Прозрачный", 8000)



furniture1.spec()
print(f"Категория: {furniture1.category()}")
print(f"Для внутреннего использования: {furniture1.indoor_use()}")
print(f"Соотношение цена/вес: {furniture1.calculate():.2f}")


chair1.spec()
print(f"Категория: {chair1.category()}")
print(f"Для внутреннего использования: {chair1.indoor_use()}")
print(f"Вычисленная высота: {chair1.calculate():.2f}")


table1.spec()
print(f"Категория: {table1.category()}")
print(f"Для внутреннего использования: {table1.indoor_use()}")
print(f" {table1.calculate():.2f} мин")


furniture_list = [furniture1, chair1, table1]

for i, item in enumerate(furniture_list, 1):
    print(f"\n--- Объект {i} ---")
    item.spec()
    print(f"{item.category()}")
    print(f"Для внутреннего использования: {item.indoor_use()}")
    print(f"Результат {item.calculate():.2f}")



print(f"Материал стула до изменения: {chair1.get_material()}")
chair1.set_material("Пластик")
print(f"Материал стула после изменения: {chair1.get_material()}")

print(f"Цена стола до изменения: {table1.get_price()}")
table1.set_price(9500)
print(f"Цена стола после изменения: {table1.get_price()}")



table1.set_price(-100)  
table1.set_weight(0)    