from vampire import Vampire, VampireDuel
v1 = Vampire()
v2 = Vampire()

v1.set_name(input("имя первого вампира: "))
v2.set_name(input("имя второго вампира: "))

duel = VampireDuel(v1, v2)
duel.night_fight()
duel.howl_at_moon()