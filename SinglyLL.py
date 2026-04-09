class Node:
    def __init__(self, info, next=None):
        self.data = info
        self.next = next

class SinglyLinkedList:
    def __init__(self, head=None):
        self.head = head
    
    def insertAtEnd(self, value):
        temp = Node(value)
        if(self.head != None):
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp
    
    def printLL(self):
        t1 = self.head
        while(t1.next != None):
            print(f"Data: {t1.data}, Next: {t1.next}")             
            t1 = t1.next
        print(f"Data: {t1.data}, Next: {t1.next}")

SLL = SinglyLinkedList()
SLL.insertAtEnd(10)
SLL.insertAtEnd(20)
SLL.insertAtEnd(30)
SLL.printLL()