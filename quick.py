def qs(arr):
       
       if len(arr)<=1:
              return arr
       pivot=arr[0] 
       left=[x for x in arr[1:] if x<= pivot]
       right=[x for x in arr[1:] if x> pivot]
       return qs(left)+[pivot]+qs(right)
arr=[10,5,7,8,9,1,5,99]
print(qs(arr))