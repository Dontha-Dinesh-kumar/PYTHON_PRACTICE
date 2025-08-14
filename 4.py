#wap to print largest n.o in array
arr=[5,8,1,3,8,7,9,4,32]
print(max(arr))
m=0
for i in arr:
    if i>m:
        m=i
print(m)