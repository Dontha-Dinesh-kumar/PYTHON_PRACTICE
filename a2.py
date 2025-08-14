
def swap_case(s):
    a="abcdefghijklmnopqrstuvwxyz"
    b=""
    for i in s:
        if i in a:
            if i==i.upper():
                b+=(i.lower())
            else: 
                b+=(i.upper())
        else:
            b+=(i)
    return b
if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)