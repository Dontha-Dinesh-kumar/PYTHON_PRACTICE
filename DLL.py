class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None

n1=Node(10)
n2=Node(20)
n3=Node(30)
n2.prev=n1
n3.prev=n2
n1.next=n2
n2.next=n3
curr=n1
print("Forward traversal")
while curr:
    print(curr.data,end="-->")
    curr=curr.next
last=n3
print()
print("Backward traversal")
while last:
    print(last.data,end="-->")
    last=last.prev