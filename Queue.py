class Queue:
    def __init__(self):
        self.queue=[]
    def enqueue(self,data):
        self.queue.append(data)
    def dequeue(self):
        self.queue.pop(0)
    def peek(self):
        return self.queue[0]
    def isempty(self):
        return len(self.queue)==0
    def disp(self):
        print(self.queue)
q=Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.disp()
print(q.peek())
q.dequeue()
q.disp()
q.dequeue()
q.disp()
q.dequeue()
q.disp()