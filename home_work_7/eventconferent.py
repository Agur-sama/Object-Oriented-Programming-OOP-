class Event():
    def __init__(self,title, location, start_date, duration_days):
        self.__title = title
        self.__location = location
        self.__start_date = start_date
        self.__duration_days = duration_days
    
    def get_title(self):
        return self.__title
    def get_location(self):
        return self.__location
    def get_statr_date(self):
        return self.__start_date
    def get_duration_days(self):
        return self.__duration_days
    
    def seter_title(self, title):
        if title.strip(): self.__title = title
        else: print('Не может быть пустум')
    def setter_duration_days(self, date):
        if date > 0: self.__duration_days = date
        else: print('Не может быть отрицательным или 0')


    def EventInfo(self):
        print(f'Событие {self.__title}')
        print(f'Место {self.__location}')
        print(f'Начало события {self.__start_date}')
        print(f'Длительность события {self.__duration_days}')

class Conference(Event):
    def __init__(self, title, location, start_date, duration_days, speakers_list):
        super().__init__(title, location, start_date, duration_days)
        self.__speakers_list = speakers_list

    def get_speakers_list(self):
        return self.__speakers_list
    def seter_speakers_list(self,list):
        if len(list) >= 0: self.seter_speakers_list = list
        else: print('Не можем мы без выступаюищих')  
    def EventInfo(self):
        super().EventInfo()
        print('Спикеры')
        for i in self.__speakers_list:
            print(f'{i}')      