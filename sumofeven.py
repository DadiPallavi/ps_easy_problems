def sumeven(a):
    sum=0
    for i in a:
        if i%2==0:
            sum +=i
    return sum
b=[1,2,3,4,5]
print(sumeven(b))
