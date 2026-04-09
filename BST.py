class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert_recursive(self, value, current=None):
        if self.root is None:            
            self.root = Node(value)
            return self.root
            
        if current is None:
            current = self.root
            
        if value < current.info:
            if current.left is None:
                current.left = Node(value)
            else:
                self.insert_recursive(value, current.left)
        elif value > current.info:
            if current.right is None:
                current.right = Node(value)
            else:
                self.insert_recursive(value, current.right)
        else:
            return "Duplicate Value"
        # return self.root       

    def insert(self, value):
        tmp = Node(value)
        if self.root is None:
            self.root = tmp        
        t1 = self.root
        while t1 != None:
            if value < t1.info:
                if t1.left is None:
                    t1.left = tmp
                    break
                else:
                    t1 = t1.left
            elif value > t1.info:
                if t1.right is None:
                    t1.right = tmp
                    break
                else:
                    t1 = t1.right
            else:
                print("Duplicate Value")
                break            

    # def insert(self, value):
    #     if self.root is None:
    #         self.root = Node(value)
    #     else:
    #         self._insert_recursive(self.root, value)
    
    # def _insert_recursive(self, current_node, value):
    #     if value < current_node.info:
    #         if current_node.left is None:
    #             current_node.left = Node(value)
    #         else:
    #             self._insert_recursive(current_node.left, value)
    #     elif value > current_node.info:
    #         if current_node.right is None:
    #             current_node.right = Node(value)
    #         else:
    #             self._insert_recursive(current_node.right, value)
    #     else:
    #         print("Duplicate value")        

    def searching(self, value):
        t1 = self.root
        while t1 != None:
            if value < t1.info:
                t1 = t1.left
            elif value > t1.info:
                t1 = t1.right
            else: 
                return True
        return False
    
    def delete(self, value, current):
        if current is None:
            return current                
        
        if value < current.info:
            current.left = self.delete(value, current.left)
        elif value > current.info:
            current.right = self.delete(value, current.right)       
        else:            
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left      
            else:
                tmp = current.right
                while tmp.left is not None:
                    tmp = tmp.left
                current.info = tmp.info
                current.right = self.delete(tmp.info, current.right)
        return current
                     
    


def inorder(Node):
    if Node is not None:
        inorder(Node.left)
        print(Node.info, end=" ")
        inorder(Node.right)

        



bst = BST()
bst.insert_recursive(20)
bst.insert_recursive(30)
bst.insert_recursive(15)
bst.insert_recursive(18)
bst.insert_recursive(25)
bst.insert_recursive(50)
bst.insert_recursive(23)
# print(bst.root)
# print(bst.searching(20))
inorder(bst.root)
bst.root = bst.delete(30, bst.root)
print()
inorder(bst.root)

