import re  

class Event:
    def __init__(self, name, date, location):
        self.name = name
        self.date = date
        self.location = location

    def __setattr__(self, name, value):
        if name == 'name':

            if not isinstance(value, str) or not value.strip():
                raise ValueError("Имя должно быть непустой строкой.")
            super().__setattr__(name, value.strip()) 

        elif name == 'date':
            if not isinstance(value, str):
                raise ValueError("Дата должна быть строкой.")
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', value):
                raise ValueError("Дата должна быть в формате ГГГГ-ММ-ДД.")
            super().__setattr__(name, value)

        elif name == 'location':

            if not isinstance(value, str) or not value.strip():
                raise ValueError("должно быть непустой строкой.")
            super().__setattr__(name, value.strip())

        else:
            super().__setattr__(name, value)

    def __getattribute__(self, name):
        return object.__getattribute__(self, name)

    def __getattr__(self, name):
        if name == 'Organizer':
            return "Community Group"
        return f"Атрибут '{name}' не существует."

    def __delattr__(self, name):
        if name in ('name', 'date', 'location'):
            raise AttributeError(f"Нельзя удалить '{name}'")
        else:
            super().__delattr__(name)

    


event = Event("Tech Meetup", "2025-12-04", "Moscow")


print(event.name)         
print(event.date)          
print(event.location)     


print(event.Organizer)   


print(event.nonexistent)   


event.name = "New Name"
print(event.name)          