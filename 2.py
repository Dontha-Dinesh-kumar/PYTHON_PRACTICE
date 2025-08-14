#WAp to print prime nos in the array
arr=[1,2,3,44,5,66,97,13]
def a(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
        return True
for i in arr:
    if a(i):
        print(i)
            
