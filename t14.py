a=int(input())

if a%4==0 or a%400==0:
    print("It is Leap year")
elif a%100!=0:
    print("It is not Leap year")