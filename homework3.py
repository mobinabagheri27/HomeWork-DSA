class Node:
    def __init__(self, d):
        self.data = d
        self.next = None

class clinked_list:
    def __init__(self):
        self.head = None

    def insert_first(self, x):
        A = Node(x)
        if self.head is None:
            self.head = A
            A.next = A
            return
        C = self.head
        while C.next != self.head:
            C = C.next
        C.next = A
        A.next = self.head
        self.head = A

    def insert_last(self, x):
        A = Node(x)
        if self.head is None:
            self.head = A
            A.next = A
            return
        C = self.head
        while C.next != self.head:
            C = C.next
        C.next = A
        A.next = self.head

    def insert_after(self, x, y):      
        if self.head is None:
            print("not found")
            return
        C = self.head
        while C.data != y:
            C = C.next
            if C == self.head:
                print("not found")
                return
        A = Node(x)
        A.next = C.next
        C.next = A

    def insert_before(self, x, y):     
        if self.head is None:
            print("not found")
            return
        if self.head.data == y:
            self.insert_first(x)
            return
        C = self.head
        while C.next.data != y:
            C = C.next
            if C.next == self.head:
                print("not found")
                return
        A = Node(x)
        A.next = C.next
        C.next = A