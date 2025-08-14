n,h=map(int,input().split())
a=0

b=input().split()
for i in range(n):
    if int(b[i])>h:
        a+=2
    elif int(b[i])<=h:
        a+=1
print(a)