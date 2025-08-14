# a=(input())
# b=["0","1","2","3","5","6","8","9"]
# c=1
# for i in a:
#     if i in b:
        
#             print("NO")
#             c=0
#             break
#     elif "4" not in a or "7" not in a:
#          print("NO")
#          c=0
#          break

# if c==1:
    
#     print("YES")
n = input()
count = 0

# Count lucky digits
for digit in n:
    if digit == '4' or digit == '7':
        count += 1

# Check if count itself is a lucky number
def is_lucky(s):
    for ch in s:
        if ch != '4' and ch != '7':
            return False
    return True

if is_lucky(str(count)):
    print("YES")
else:
    print("NO")
