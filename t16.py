a=input()

if (a>='A' and a<='Z') or (a>='a' and a<='z'):
    print("Alphabet")
elif a>='0' and a<='9':
    print("Digits")
else:
    print("Special characters")