L,B=map(int, input().split())
a=0
while L<=B:
    L*=3
    B*=2
    a+=1
print(a)