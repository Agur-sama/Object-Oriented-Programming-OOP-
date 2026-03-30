class Constellation():
    sky_map = {}

    def __new__(cls,name:str,stars:str):
        if not name.startswith("const_"):
            raise ValueError("Созвездие должно иметь префикс ’const_’")
        const_id = name[6:]
        instance = super().__new__(cls)
        
        cls.sky_map[const_id] = instance

        setattr(instance, f"c{const_id}", stars)

        return instance

    def __init__(self, name: str, stars: int):
        pass
    



