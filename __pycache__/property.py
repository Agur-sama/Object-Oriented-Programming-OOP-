class Group:
    def __init__(self,name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    
g = Group('maks')
print(g.name
)        