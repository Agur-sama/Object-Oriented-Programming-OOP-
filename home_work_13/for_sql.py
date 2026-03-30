import datetime


class Field:
    def __init__(self, field_type, max_length=None, null=False, default=None):
        self.field_type = field_type
        self.max_length = max_length
        self.null = null
        self.default = default
    
    def to_sql(self, name):
        type_mapping = {
            str: f"VARCHAR({self.max_length})" if self.max_length else "VARCHAR(255)",
            int: "INTEGER",
            datetime.date: "DATE",
        }
        sql_type = type_mapping.get(self.field_type, "TEXT")
        parts = [sql_type]
        if not self.null:
            parts.append("NOT NULL")
        
        # DEFAULT или не дефолт
        if self.default is not None:
            default_value = self._format_default_for_sql()
            if default_value is not None:
                parts.append(f"DEFAULT {default_value}")
        return f"{name} {' '.join(parts)}"
    
    def _format_default_for_sql(self):
        # знал, что могут спросить, callable проверят является ли вызываемый обьект функцией)   а так простаяя проверка если функция для datetime.date.today 
        if callable(self.default):
            value = self.default()
        else:
            value = self.default
        if value is None:
            return None
        elif isinstance(value, str):
            # Экранируем кавычки внутри строки, ну так правильно для sql база тех части
            escaped = value.replace("'", "''")
            return f"'{escaped}'"
        elif isinstance(value, datetime.date):
            return f"'{value.isoformat()}'" # формат YYYY-MM-DD
        elif isinstance(value, int):
            return str(value)
        else:
            return f"'{str(value)}'"



class CharField(Field):
    def __init__(self, max_length=255, null=False, default=''):
        super().__init__(str, max_length, null, default)


class IntegerField(Field):
    def __init__(self, null=False, default=0):
        super().__init__(int, None, null, default)


class DateField(Field):
    def __init__(self, null=False, default=datetime.date.today):
        super().__init__(datetime.date, None, null, default)



class ModelBase(type):
    def __new__(cls, name, bases, attrs):
        fields = {}
        for attr_name, attr_value in list(attrs.items()):
            if isinstance(attr_value, Field):
                fields[attr_name] = attr_value
                # Удаляем поле из attrs, чтобы оно не стало атрибутом класса 
                del attrs[attr_name]
        

        new_class = super().__new__(cls, name, bases, attrs)
        new_class._fields = fields
        return new_class



class Model(metaclass=ModelBase):
    
    def __init__(self, **kwargs):
        for name, field in self._fields.items():
            if name in kwargs:
                # Используем переданное значение пользака
                value = kwargs[name]
            elif field.default is not None:
                # Используем значение по умолчанию
                if callable(field.default):
                    value = field.default()
                else:
                    value = field.default
            else:
                value = None
            
            # Устанавливаем значение атрибута во время выполнения кода, тк заранее нам не известно, что да как аааааааа!!!!
            setattr(self, name, value)
    
    @classmethod
    def create_table(cls, table_name):
        # Собираем SQL-представление каждого поля
        columns = []
        for name, field in cls._fields.items():
            columns.append(field.to_sql(name))
        
        columns_sql = ",\n    ".join(columns)
        sql = f"CREATE TABLE IF NOT EXISTS {table_name} (\n    {columns_sql}\n);"
        
        print(f"(a) Запрос на создание таблицы:\n{sql}\n")
    
    def save(self):
        field_names = list(self._fields.keys())
        values = []
        for name in field_names:
            value = getattr(self, name, None)
            values.append(self._format_value_for_sql(value))
        
        # Формируем INSERT запрос
        fields_sql = ", ".join(field_names)
        values_sql = ", ".join(values)
        sql = f"INSERT INTO memberships ({fields_sql}) VALUES ({values_sql});"
        
        # Выводим на печать
        print(f"(b) Запрос на вставку данных:\n{sql}")
    
    def _format_value_for_sql(self, value):
        if value is None:
            return "NULL"
        elif isinstance(value, str):
            escaped = value.replace("'", "''")
            return f"'{escaped}'"
        elif isinstance(value, datetime.date):
            return f"'{value.isoformat()}'"
        elif isinstance(value, int):
            return str(value)
        else:
            # Для других типов преобразуем в строку и экранируем
            escaped = str(value).replace("'", "''")
            return f"'{escaped}'"




class Membership(Model):
    member_name = CharField(max_length=100)
    club = CharField(max_length=150)
    join_date = DateField()
    fee_paid = IntegerField()



if __name__ == "__main__":
    # (a) Создание таблицы
    Membership.create_table('memberships')
    
    # (b) Создание и сохранение экземпляра
    membership = Membership(
        member_name='Olga Petrova',
        club='Photography Club',
        join_date=datetime.date(2023, 9, 12),
        fee_paid=1200,
    )
    membership.save()