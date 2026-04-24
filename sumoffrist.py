n=int(input("enter the number:"))
last=n%10
temp=n
while temp>=10:
    temp=temp//10
frist=temp
middle=0
temp=n//10
while temp>=10:
    dig=temp%10
    middle+=dig
    temp=temp//10
sum=frist+last
if(middle==sum):
    print("equal")
else:
    print("not equal")
