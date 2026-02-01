a=int(input())
count=0
dig=0
for i in range(1,a+1):
    if(i%2==0):
        count=count+1
    else:
        dig=dig+1

print(dig)
print(count)