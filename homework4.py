class Node:
    def __init__(self, d):
        self.data = d
        self.next = None

class clinked_list:
    def __init__(self):
        self.head = None

    def del_all(self):
        if self.head is None:
            print("no data found")
            return
        C = self.head.next            
        while C != self.head:          
            A = C                      
            C = C.next                 
            del A                      
        self.head = None               


n1 = Node(1)
n2 = Node(2)
n3 = Node(3)
n1.next = n2
n2.next = n3
n3.next = n1

L = clinked_list()
L.head = n1
L.del_all()
print(L.head)    