n,m,a,b=map(int,input().split())
if (b/m>a):
    print(a*n)
else:
    print((((n//m)*b))+(min((n%m)*a,b)))
    