n=int(input())
if n%100==0:
    if n%400==0:
        print("it is is leap yewar")
    else:
        print("it is not leap")
elif n%4==0:
    print("it is leap year")
else:
    print("It not leap")