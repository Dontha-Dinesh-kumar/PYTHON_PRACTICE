#WAP to check whether n.o is a perfect n.o or not
n=int(input())
s=0
for i in range(1,n):
    if n%i==0:
        s+=i
print(s)
if s==n:
    print("it is perfect n.o")