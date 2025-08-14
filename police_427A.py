n=int(input())
a= map(int,input().split())

#-1----> crime
#+ive ---> police recrited
untreat=0
police=0

for i in a:
    if i ==-1:
        if police>0:
            police-=1
        else:
            untreat+=1
    else:
        police+=i
print(untreat)