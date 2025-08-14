s=["flower","flow","flight"]
p=s[0]
a=""
for i in range(len(s)):
    for j in range(len(s[i])):
        char=s[0]
        if s[i][j]  in p:
            p+=s[i][j]
            if s[i]==s[-1]:
                a+=s[i][j]

print(p[:2],a)