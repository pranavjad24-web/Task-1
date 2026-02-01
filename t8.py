a=int(input())
print("Divisible"*(a%5==0 and a%11==0) + "Not Divisible"*(a%5!=0 and a%11!=0))