a=int(input())
b=int(input())
c=int(input())

if a==b==c:
    print("Equilateral triangle")
elif a==b or b==c or c==a:
    print("Isoceles triangle")
elif a!=b and b!=c and c!=a:
    print("Scalene triangle")
