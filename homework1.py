class Node:
    def __init__(self, d):
        self.data = d
        self.next = None

class Linked_list:
    def __init__(self):
        self.head = None

    def insert_last(self, x):
        if self.head is None:
            self.head = Node(x)
            return
        A = Node(x)          
        C = self.head       
        while C.next:        
            C = C.next
        C.next = A           

    def show(self):
        C = self.head        
        while C:             
            print(C.data, end=" -> ")
            C = C.next
        print("None")

L = Linked_list()
for x in [10, 20, 30, 40, 50, 60, 70]:
    L.insert_last(x)
L.show()