bal=int(input())
withdrawl=int(input())
min=bal-withdrawl
if (withdrawl%100==0 and withdrawl<=bal and min>=500):
    print("Successful")
else:
    print("rejected")

