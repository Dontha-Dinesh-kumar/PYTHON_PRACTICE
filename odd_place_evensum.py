# lst=[2,3,7,5,1,4,6,8,9]
# sum=0
# for i in range(len(lst)):
#     if (i%2)==1:
#         if ((lst[i])%2)==0:
#             sum+=lst[i]

# print(sum)

l=list(map(int,input().split()))
sum=0
for i in l:
    if i%2==0 and (l.index(i))%2==1:
        sum+=i
print(sum)