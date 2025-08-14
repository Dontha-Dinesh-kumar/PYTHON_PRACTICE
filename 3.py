#WAP to find perfect no in array
arr=[2,4,5,6,7,8,9,28,496]
for i in arr:
    s=0
    for j in range(1,i):
        if i%j==0:
            s+=j
            
    if s==i:print(i)