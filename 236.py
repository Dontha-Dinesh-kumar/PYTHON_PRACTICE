a=input()
b=[]
for i in a:
    b.append(i)
b=set(b)
if len(b)%2==0:
    print("CHAT WITH HER!")
else:
    print("IGNORE HIM!")