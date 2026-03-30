class Node:
    def __init__(self, data):
        self.__piece = data
        self.__piece_next = None
        self.__piece_prev = None

    @property
    def piece(self):
        return self.__piece

    @property
    def next(self):
        return self.__piece_next

    @property
    def prev(self):
        return self.__piece_prev

    def set_next(self, node):
        self.__piece_next = node

    def set_prev(self, node):
        self.__piece_prev = node


class DoublyLinkedList:
    def __init__(self):
        self.__first = None
        self.__last = None

    def display(self):
        if self.__first is None:
            print('Нет частей')
            return
        elements = []
        current = self.__first
        while current is not None:
            elements.append(str(current.piece))
            current = current.next
        print("Части:", " - ".join(elements))

    def __is_power_of_two(self, value):
        return value > 0 and (value & (value - 1)) == 0

    def insert(self, value):
        if not self.__is_power_of_two(value):
            return

        new_node = Node(value)

        if self.__first is None:
            self.__first = new_node
            self.__last = new_node
        else:
            new_node.set_next(self.__first)
            self.__first.set_prev(new_node)
            self.__first = new_node

    def delete(self, value):
        current = self.__first

        while current is not None:
            if current.piece == value:
                if current.prev is None:
                    self.__first = current.next
                    if self.__first:
                        self.__first.set_prev(None)
                else:
                    current.prev.set_next(current.next)

                if current.next is None:
                    self.__last = current.prev
                    if self.__last:
                        self.__last.set_next(None)
                else:
                    current.next.set_prev(current.prev)

            current = current.next
