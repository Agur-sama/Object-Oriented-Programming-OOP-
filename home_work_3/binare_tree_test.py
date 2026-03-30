import random
from binary_tree import ValuedTree

# создаём дерево
vt = ValuedTree()

for i in range(31):
    vt.insert_content(random.randint(11, 51))

print("Структура дерева:")
def inorder(node, level=0, prefix="Root: "):
    if node is None:
        return
    print(" " * (level * 4) + prefix + str(node.value))
    inorder(node.left, level + 1, "L--- ")
    inorder(node.right, level + 1, "R--- ")

inorder(vt._ValuedTree__root_content)   

print("\nПоиск элементов:")
node = vt.search_content(24)
print("24 ->", node.value if node else None)

node = vt.search_content(64)
print("64 ->", node.value if node else None)

node = vt.search_content(44)
print("44 ->", node.value if node else None)
