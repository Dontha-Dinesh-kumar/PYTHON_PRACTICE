class Node:
    def __init__(self,data):
        self.data=data
        self.ref=None
class LL:
    def __init__(self):
        self.head=None
    def print_LL(self):
        if self.head is None:
            print("Linked List is empty")
        else:
            n=self.head
            while n is not None:
                print(n.data,end=" ---> ")
                n=n.ref
            print(None)
    def add_begin(self,data):
        newnode=Node(data)
        newnode.ref=self.head
        self.head=newnode
    def add_end(self,data):
        newnode=Node(data)
        if self.head is None:
            self.head=newnode
        else:
            n=self.head
            while n.ref is not None:
                n=n.ref
            n.ref =newnode

LL1=LL()
LL1.print_LL()
LL1.add_begin(50)
LL1.add_begin(40)
LL1.add_begin(30)

LL1.print_LL()
LL1.add_end(20)
LL1.add_end(85)
LL1.add_end(80)
LL1.print_LL()