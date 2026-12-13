class Node:
    def __init__(self, d):
        self.data = d
        self.next = None

class Linked_list:
    def __init__(self):
        self.head = None

    def insert_first(self, x):
        A = Node(x)
        A.next = self.head
        self.head = A

    def del_all(self):
        if self.head is None:
            print("no data found")
            return
        while self.head:
            c = self.head
            self.head = self.head.next
            del c

L = Linked_list()
L.insert_first(1)
L.insert_first(2)
L.del_all()
print(L.head)    