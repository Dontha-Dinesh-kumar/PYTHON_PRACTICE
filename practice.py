n = int(input()) 
words = []
for _ in range(n):
    word = input().strip()
    words.append(word)

for i in words:
    if len(i)<11:
        print(i)
    else:
        print(i[0],end="")
        print((len(i)-2),end="")
        print(i[-1])

 
