fibonacci=int(input())
a, b = 0, 1
if fibonacci <= 0: 
    print("Please enter a positive integer")
elif fibonacci == 1:
    print("Fibonacci sequence up to", fibonacci, ":")
    print(a)