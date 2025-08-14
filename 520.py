n=int(input())
s=input().lower()
a=False
for i in range(26):
    if chr(97+i) in s:
        c=0
    else:
        a=True
        print("NO")
        break
if a!=True:
    print("YES")