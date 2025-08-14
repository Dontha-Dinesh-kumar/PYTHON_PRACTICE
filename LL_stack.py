class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.head=None
        self.size=0
    def push(self,data):
        new=Node(data)
        if self.head:
            self.next=self.head
        self.head=new
        self.size+=1
    def pop(self):
        remov=self.head
        self.head=self.head.next
        self.size-=1
        return remov.data
    def peek(self):
        return self.head.data
    def isempty(self):
        return self.size==0
    def size(self):
        return self.size
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
print(s.peek())