# #Binary search
# arr=[10,20,30,40,50]
# t=40
# def BS(arr,t):
#     arr=sorted(arr)
#     mid=len(arr)//2
#     if arr[mid]==t:
#         return (mid)
#     elif arr[mid]>t:
#         for i in range():
#             if arr[mid]>t:
#                 mid+=1
#             elif arr[mid]==t:
#                 return (mid)
#     else:
#         for i in range(mid):
#             if arr[mid]<t:
#                 mid-=1
#             elif arr[mid]==t:
#                 return (mid)
# print(BS(arr,t))


arr=[10,25,15,18,75,100]
t=75
def BS(arr,t):
    l=0
    r=len(arr)-1
    while l<=r:
        mid=(l+r)//2
        if t==arr[mid]:
            return mid
        if arr[mid]<t:
            l=mid+1
        else:
            r=mid-1            
    return (-1)

print(BS(arr,t))