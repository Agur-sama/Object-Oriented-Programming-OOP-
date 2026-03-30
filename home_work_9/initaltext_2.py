class InitialText:
    def __init__(self, text):
        print('Start InitialText.__init__')
        self.__initial = text
        print('End InitialText.__init__')
    
    def get_text(self):
        return self.__initial


class VowelRemover(InitialText):
    def __init__(self, text):
        print("Start VowelRemover.__init__")
        InitialText.__init__(self, text) 
        self.__consonants_only = self.__remove()
        print("End VowelRemover.__init__")

    def __remove(self):
        vol = "aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ"
        return ''.join(i for i in self.get_text() if i not in vol)
    
    def get_consonants_only(self):
        return self.__consonants_only


class VowelDeletionCounter(InitialText):
    def __init__(self, text):
        print("Start VowelDeletionCounter.__init__")
        InitialText.__init__(self, text)  
        self.__deleted_vowels = self.__count_deleted_vowels()
        print("End VowelDeletionCounter.__init__")

    def __count_deleted_vowels(self): 
        vowels = "aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ"
        return sum(1 for ch in self.get_text() if ch in vowels)

    def get_deleted_vowels(self):
        return self.__deleted_vowels
    

class ConsonantOnlyText(VowelRemover, VowelDeletionCounter):
    def __init__(self, text):
        print("Start ConsonantOnlyText.__init__")
        VowelRemover.__init__(self, text)         
        VowelDeletionCounter.__init__(self, text) 
        print("End ConsonantOnlyText.__init__")

    def __print_results(self):
        print(f'исходный: {self.get_text()}')
        print(f'без гласных: {self.get_consonants_only()}')
        print(f'количество удаленных: {self.get_deleted_vowels()}')

    def show(self):
        self.__print_results()


text = "Привет, мир! Hello World!"
obj = ConsonantOnlyText(text)


print("Исходный:", obj.get_text())
print("Без гласных:", obj.get_consonants_only())
print("Удалено гласных:", obj.get_deleted_vowels())
obj.show()
