s=input("enter the sentence:")
r=""
for i in s:
    r=i+r
vowels="AEIOUaeiou"
for j in r:
    if j in vowels:
        print(j,end="")