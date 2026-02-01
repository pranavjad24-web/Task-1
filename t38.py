perfect_number=int(input())
sum_of_factors=0
for i in range(1,perfect_number):
    if perfect_number%i==0:
        sum_of_factors+=i   
if sum_of_factors==perfect_number:
    print("Perfect Number")
else:
    print("Not a Perfect Number")