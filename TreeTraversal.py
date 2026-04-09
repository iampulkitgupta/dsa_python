class Node:
    def __init__(self, value):
        self.info = value
        self.left = None
        self.right = None

class TreeTravers:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        temp = Node(value)
        if self.root == None:
            self.root = temp
        else:
            t1 = self.root
            while t1 != None:
                if value < t1.info:
                    if t1.left is None:
                        t1.left = temp
                        break
                    else:
                        t1 = t1.left
                elif value > t1.info:
                    if t1.right is None:
                        t1.right = temp
                        break
                    else:
                        t1 = t1.right
                else:
                    print("Duplicate value")
                    break

def inorder(node):
    if node is not None:
        inorder(node.left)
        print(node.info, end=" ")
        inorder(node.right)
            
def preorder(node):
    if node is not None:
        print(node.info, end=" ")
        preorder(node.left)
        preorder(node.right)

def postorder(node):
    if node is not None:
        postorder(node.left)
        postorder(node.right)
        print(node.info, end=" ")

# t = TreeTravers()
# t.insert(10)
# t.insert(20)
# t.insert(40)
# t.insert(30)
# t.insert(50)
# t.insert(60)
# t.insert(70)
# t.insert(65)
# t.insert(80)
# t.insert(90)
# t.insert(100)

t = Node(10)
t.left = Node(20)
t.right = Node(30)
t.left.left = Node(40)
t.left.right = Node(50)
t.right.left = Node(60)
t.right.right = Node(70)
t.left.left.left = Node(80)
t.left.left.right = Node(90)
t.left.right.left = Node(100)

print("Inorder Traversal:")
inorder(t)
print("\nPreorder Traversal:")
preorder(t)  
print("\nPostorder Traversal:")
postorder(t)
print()
