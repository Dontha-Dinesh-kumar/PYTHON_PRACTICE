class Tree:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
node1=Tree(1)
node2=Tree(2)
node3=Tree(3)
node4=Tree(4)
node5=Tree(5)
node6=Tree(6)
node7=Tree(7)
node1.left=node2
node1.right=node3
node2.left=node4
node2.right=node5
node3.left=node6
node3.right=node7
print(node1.right.data)


def preorder(node):
    if node is None:
        return 
    print(node.data,end=",")
    preorder(node.left)
    preorder(node.right)

preorder(node1)
print()

def inorder(node):
    if node is None:
        return 
    inorder(node.left)
    print(node.data,end=",")  
    inorder(node.right)

inorder(node1)
