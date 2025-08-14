n=int(input())
a=0
b=1
if n<2:
    print(n)
for i in range(2,n+1):
    a,b=b,a+b
print(b)