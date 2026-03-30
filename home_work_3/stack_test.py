from stack import Stack 
stack = Stack(reverse_pop=True)

stack.push(10)
stack.push(20)
stack.push(30)

print("Верхний элемент", stack.peek())   
popped = stack.pop()
print("нижний:", popped)             
print("Размер", stack.size())         
print("Верхний элемент", stack.peek())  

