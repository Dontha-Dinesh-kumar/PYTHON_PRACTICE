
# stack=[]
# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)
# print(stack)
# print(stack.pop())
# print(stack.pop())
# print(stack.pop())
# print(stack.pop())
# print(stack)#
class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,ele):
        return self.stack.append(ele)
    def pop(self):
        return self.stack.pop()
    def peer(self):
        return self.stack[-1]
    def size(self):
        return len(self.stack)
    def isempty(self):
        return len(self.stack)==0
    def display(self):
        return self.stack
s=Stack()
s.push(40)
s.push(60)
s.push(80)
s.push(100)
print(s.display())
print(s.pop())
print(s.pop())
print(s.size())
print(s.peer())
print(s.isempty())
print(s.display())