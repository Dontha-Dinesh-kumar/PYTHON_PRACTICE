a=input()
a=(a.split(" "))
N=int(a[0])
M=int(a[1])
if N%M==0:
    print(N//M)
else:
    print((N//M)+(N%M))