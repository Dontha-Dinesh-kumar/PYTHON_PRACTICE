n=int(input()) #taking input function from the user
if n%2==0:     #checking whether the "n" is even
    b=0        #assigning b with 0
    for i in range(3):   #using the for loop for 3 times
        b+=(n+1)         #
        n+=1
    print(b)
else:
    a=1
    for i in range(3):
        a*=(n+1)
        n+=1
    print(a)