factorial=int(input())
if factorial<0:
    print("Factorial does not exist for negative numbers")      
elif factorial==0:
    print("The factorial of 0 is 1")
else:
    fact=1
    for i in range(1,factorial+1):
        fact=fact*i
    print("The factorial of",factorial,"is",fact)