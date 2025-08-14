a=input().split("+")
b=[]
for i in a:
    b.append(int(i))
b.sort()
a=[]
for i in b:
    a.append(str(i))
print("+".join(a))
