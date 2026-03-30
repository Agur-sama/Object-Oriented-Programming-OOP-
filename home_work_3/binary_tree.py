class KeyedNode:
    def __init__(self, keyed_val):
        self.__node_content = keyed_val   
        self.__left_path = None
        self.__right_path = None

    @property
    def value(self):
        return self.__node_content

    @property
    def left(self):
        return self.__left_path

    @property
    def right(self):
        return self.__right_path

    def set_left(self, node):
        self.__left_path = node

    def set_right(self, node):
        self.__right_path = node


class ValuedTree:
    def __init__(self):
        self.__root_content = None   
    
    def insert_content(self, value):
        if self.__root_content is None:
            self.__root_content = KeyedNode(value)
        else:
            self.__insert_content_helper(self.__root_content, value)
    
    def __insert_content_helper(self, current_node, value):
        if value <= current_node.value:
            if current_node.left is None:
                current_node.set_left(KeyedNode(value))
            else:
                self.__insert_content_helper(current_node.left, value)
        else:
            if current_node.right is None:
                current_node.set_right(KeyedNode(value))
            else:
                self.__insert_content_helper(current_node.right, value)
    
    def search_content(self, value):
        return self.__search_content_helper(self.__root_content, value)
    
    def __search_content_helper(self, current_node, value):
        if current_node is None:
            return None
        if current_node.value == value:
            return current_node
        elif value <= current_node.value:
            return self.__search_content_helper(current_node.left, value)
        else:
            return self.__search_content_helper(current_node.right, value)
