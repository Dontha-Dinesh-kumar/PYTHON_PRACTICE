#wap to print 2nd largest value in array
arr=[2,5,99,140,760,120]
arr.sort()
print(arr[-2])
l=0
sl=0
prev=0
for i in arr:
    if i>l:
        l=i
for i in arr:
    if i!=l and i>sl:
        sl=i       

print(sl)