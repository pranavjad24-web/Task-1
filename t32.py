n=int(input())
t=n
r=0
while t>0:
    r=r*10+t%10
    t//=10

if r==n:
    print("Palindrome") 
else:
    print("Not Palindrome")
