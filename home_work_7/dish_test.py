from dish import Dishware, Plate, Cup, Bowl

plate1 = Plate('Тарелка', "Обеденная", "Фарфор", 400)
cup1 = Cup("Чашка для кофе", "Керамика", 250)
bowl1 = Bowl("Супница", "Стекло", 600)
plate2 = Plate('что-то', "Десертная", "Фаянс", 300)

dishes = [plate1, cup1, bowl1, plate2]

print("предметы посуды")
for d in dishes:
    print(f"{d} — {d.serve()}")

dishes = [d for d in dishes if not isinstance(d, Plate)]

print("удаления тарелок")
for d in dishes:
    print(f"{d} — {d.serve()}")