def season(month):
    if not isinstance(month, int):
        raise TypeError("Месяц должен быть целым числом")
    if month < 1 or month > 12:
        raise ValueError("Месяц должен быть в диапазоне от 1 до 12")
    if month in (12, 1, 2):
        return "Winter"
    elif month in (3, 4, 5):
        return "Spring"
    elif month in (6, 7, 8):
        return "Summer"
    else:
        return "Autumn"
