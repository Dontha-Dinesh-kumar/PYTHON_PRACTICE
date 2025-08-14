# def twoSum( nums, target):
        
#         num_map = {}  
        
#         for i, num in enumerate(nums):
#             complement = target - num 
#             if complement in num_map:
#                 print(num_map)
#                 return [num_map[complement], i]  
#             num_map[num] = i 
#             print(num_map) 
        
#         return []  
# print(twoSum(list(map(int,input().split())),int(input())))
t=6
a=[3,3]

for i in a:
    com=t-i
    if com in a:
        if  a.index(i)<a.index(com):
            print(a.index(i),a.index(com))
        
    
