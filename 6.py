# linear search
arr=[10,25,15,18,75,100]
t=18
if t in arr:
    for i in range(len(arr)):
        if t==arr[i]:
            print(i)
else:
    print("NO target found",-1)
