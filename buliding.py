lst=[2,3,4,3,2,3,5,4,2]
a=0
count=0
for i in lst:
    if a<i:
        a=i
        count+=1
print(count)