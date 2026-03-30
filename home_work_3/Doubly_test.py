from doublyLinkedList import DoublyLinkedList, Node
dll = DoublyLinkedList()

dll.insert(3)   
dll.insert(4)   
dll.insert(5)   
dll.insert(8)  
dll.insert(9)   
dll.insert(16)  

print("Initial Doubly Linked List:")
dll.display()

dll.insert(32)  
print("After inserting 32:")
dll.display()

dll.delete(8)
print("After deleting all 8s:")
dll.display()
 