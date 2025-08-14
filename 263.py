n=5
c=[]
for i in range(n):
    a=input().split()
    c.append(a)
for i in range(n):        
        for j in range(n):
            if "1"==c[i][j]:
                print(abs(3-(i+1))+abs(3-(j+1)))
