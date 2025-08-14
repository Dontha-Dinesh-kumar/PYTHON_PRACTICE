y=int(input())
if 1986<y<2013:
    print(2013)

else:
    b=y+1
    for i in range(100):
        a=(list(set(str(b))))
        
        if len(a)<4:
            b+=1
        else:
            if y!=b:
                print(b) 
                break
            else:
                print(b+1)
                break