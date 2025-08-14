n=int(input())
c=0
for i in range(2,n):
    for j in range(i,n):
        if j%i==0:
            continue
        else:
            c+=1
print(c)