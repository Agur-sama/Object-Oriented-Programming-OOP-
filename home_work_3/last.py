class Queue:
    def __init__(self, enqueue_negated=False):
        self.__front = None
        self.__rear = None
        self.__enqueue_negated = enqueue_negated

    def enqueue(self, element):
        value = -element if self.__enqueue_negated else element
        
        new_node = self.__Node(value)
        
        if self.__rear is None:
            self.__front = self.__rear = new_node
        else:
            self.__rear.next = new_node
            self.__rear = new_node

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        
        temp = self.__front
        self.__front = self.__front.next
        
        if self.__front is None:
            self.__rear = None
            
        return temp.data

    def is_empty(self):
        return self.__front is None

    def get_queue(self):
        result = []
        current = self.__front
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        return str(self.get_queue())

    class __Node:
        def __init__(self, data):
            self.data = data
            self.next = None