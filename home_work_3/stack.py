class Node:
    def __init__(self, data):
        self.data = data   
        self.next = None  


class Stack:
    def __init__(self, reverse_pop=False):
        self.__top = None      
        self.__bottom = None   
        self.__size = 0         
        self.__reverse_pop = reverse_pop

    def push(self, item):
        new_node = Node(item)
        if self.__top is None:           
            self.__top = self.__bottom = new_node
        else:
            new_node.next = self.__top   
            self.__top = new_node       
        self.__size += 1

    def pop(self):
        if self.is_empty():
            return None

        if self.__reverse_pop:
            if self.__bottom is None:
                return None
            if self.__top == self.__bottom: 
                value = self.__bottom.data
                self.__top = self.__bottom = None
                self.__size -= 1
                return value
            current = self.__top
            while current.next != self.__bottom:
                current = current.next
            value = self.__bottom.data
            self.__bottom = current
            self.__bottom.next = None
            self.__size -= 1
            return value
        else:
            value = self.__top.data
            self.__top = self.__top.next
            if self.__top is None:
                self.__bottom = None
            self.__size -= 1
            return value

    def peek(self):
        if self.is_empty():
            return None
        return self.__top.data

    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0


