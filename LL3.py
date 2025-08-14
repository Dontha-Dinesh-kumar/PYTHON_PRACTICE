class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
n1=Node(10)
n2=Node(20)
n3=Node(30)
n4=Node(40)

n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n1
n1.prev=n4
n2.prev=n1
n3.prev=n2
n4.prev=n3
curr=n1
print(curr.data,end="-->")
curr=n2
while curr!=n1:
    print(curr.data,end="-->")
    curr=curr.next