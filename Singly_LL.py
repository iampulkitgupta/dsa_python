class Node:
    def __init__(self, info, next=None):
        self.data = info
        self.next = next


class SinglyLinkedList:
    def __init__(self, head=None):
        self.head = head

    def insertAtEnd(self, value):
        tmp = Node(value)
        if self.head != None:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
                t1.next = tmp
        else:
            self.head = tmp

    def printList(self):
        t1 = self.head
        while t1.next != None:
            print(f"Data is {t1.data} Address is {t1.next}")
            t1 = t1.next
        print(f"Info is {t1.data} Address is {t1.next}")


SLL = SinglyLinkedList()
SLL.insertAtEnd(10)
SLL.insertAtEnd(20)
SLL.insertAtEnd(30)
SLL.printList()
