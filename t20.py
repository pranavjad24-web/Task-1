sp=int(input())
cp=int(input())

if sp>cp:
    print("Profit")
elif cp>sp:
    print("Loss")
elif cp==sp:
    print("No loss")