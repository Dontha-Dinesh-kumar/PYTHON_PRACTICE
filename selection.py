arr=[103,2,5,11,72,96]
for i in range(len(arr)):
    init=i
    for j in range(i+1,len(arr)):
        if arr[j]<arr[init]:
            init=j
    arr[i],arr[init]=arr[init],arr[i]
print(arr)
