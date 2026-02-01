n=int(input())
t=n
s=0
while t>0:
    d=t%10
    s+=d*d*d
    t//=10
if s==n:
    print("Armstrong")            
else:
    print("Not Armstrong")
