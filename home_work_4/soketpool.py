class SocketPool():
    __sockets = []
    __SOCKET_MAX = 22

    def __new__(cls, socket_port:int):
        if len(cls.__sockets) >= cls.__SOCKET_MAX:
            raise RuntimeError("Сокеты: лимит превышен!")
        instance = super().__new__(cls)
        cls.__sockets.append(instance)
        return instance
    def __init__(self, socket_port: int):
        self.__port = socket_port 
        def __del__(self):
            try:
                self.__class__.__sockets.remove(self)
            except ValueError:
                pass

    @property
    def port(self) -> int:
        return self.__port

    @classmethod
    def active_sockets(cls):
        return list(cls.__sockets)  

    
