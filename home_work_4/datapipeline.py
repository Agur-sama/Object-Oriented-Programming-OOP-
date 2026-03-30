class DataPipeline():
    __pipeline = None
    def __new__(cls, *args,**kwargs):
        if cls.__pipeline is None:
            cls.__pipeline=super().__new__(cls)
        return cls.__pipeline
    def __init__(self, pipeline_id=None, source=None, destination=None):
        if not hasattr(self, '_initialized') or not self._initialized:
            self.__pipeline_id: str | None = pipeline_id
            self.__source: str | None = source
            self.__destination: str | None= destination
            self._initialized: str | None = True  
    def __del__(self):
        print('Поток данных остановлен')
    def start(self):
        print(f'Запуск потока данных {self.__pipeline} ({self.source}->{self.destination})')
    def transform(self):
        print('Трансформация завершена')
    def transfer(self,data):
        print(f"Передача данных '{data}'")
    @property
    def pipeline_id(self):
        return self.__pipeline_id
    
    @property
    def source(self):
        return self.__source
    
    @property
    def destination(self):
        return self.__destination


