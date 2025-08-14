a=input()
b=[]

for i in range(len(a)):    
    b.append(a[i])
b[0]=b[0].upper()
for i in b:
    print(i,end="")
