def can(arr,n):
    type=[]
    a=sum(arr)
    for i in arr:
        if i>0:
            type.append(i)
    len_t=len(type)
    return min(a//(n-1),len_t)
arr=[1,2,3,4]
n=4
print(can(arr,n))