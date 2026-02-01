a=int(input())
b=int(input())
c=int(input())

d=b**2-4*a*c

if d>0:
    print("distinct and real roots")
elif d==0:
    print("Equal and real roots")
elif d<0:
    print("No real roots")