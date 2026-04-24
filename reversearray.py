def rev_ar(a):
    b=[]
    for i in range(len(a)-1,-1,-1):
        b.append(a[i])
    return b
h=[1,2,3,4,5]
print(rev_ar(h))
