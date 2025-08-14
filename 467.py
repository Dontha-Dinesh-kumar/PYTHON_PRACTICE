n=int(input())
d=[]
count=0
for i in range(n):
    (a,b)=map(int,input().split())
    d.append((a,b))
    if a<b and (b-a)>1:count+=1
print(count)
