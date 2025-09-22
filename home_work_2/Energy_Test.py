from EnergyConverter import EnergyConventer

for i in range(10):
    joules = float(input(f'Введите число в {i} раз '))
    converter = EnergyConventer(joules)
    calories = converter.to_calories()
    kwh = converter.to_kwh()
    print(f"Энергия в калориях: {calories}")
    print(f"Энергия в киловатт-часах: {kwh}")