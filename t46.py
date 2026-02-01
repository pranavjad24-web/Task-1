n=int(input())
t=n
s=0
while t>0:
    s+=t%10
    t//=10
print("Harshad" if n%s==0 else "Not Harshad")
