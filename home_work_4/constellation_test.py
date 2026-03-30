from constellation_class import Constellation

c1 = Constellation("const_orion", 81)
c2 = Constellation("const_ursa", 20)

try:
    c3 = Constellation("asterism_bigdipper", 7)
except ValueError as e:
    print("Ошибка:", e)

print("c1.corion:", c1.corion) if hasattr(c1, "corion") else print("c1.corion не найден")
print("c2.cursa:", c2.cursa) if hasattr(c2, "cursa") else print("c2.cursa не найден")

print("Constellation.sky_map:", Constellation.sky_map)
