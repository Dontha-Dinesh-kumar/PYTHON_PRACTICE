a,b,c=map(int,input().split())
p=0
for i in range(1,c+1):
    p+=(a*i)
if (p-b)>-1:
    print(p-b)
else:
    print(0)
