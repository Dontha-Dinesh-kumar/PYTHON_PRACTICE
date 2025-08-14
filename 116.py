n=int(input())
c=0
d=0
for i in range(n):
    a,b=map(int,input().split())
    c+=(b-a)
    if c>d:
        d=c
print(d)