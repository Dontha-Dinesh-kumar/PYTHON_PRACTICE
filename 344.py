n = int(input())
a = []
for i in range(n):
    a.append(int(input()))

b = [a[0]]  # Always include the first element
for i in range(1, n):
    if a[i] != a[i - 1]:
        b.append(a[i])

print(len(b))
