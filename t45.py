import math
n=int(input())
t=n
s=0
while t>0:
    s+=math.factorial(t%10)
    t//=10
print("Strong" if s==n else "Not Strong")
