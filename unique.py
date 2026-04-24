def unique(a):
    r=[]
    for i in a:
        if i not in r:
            r.append(i)
    return r
b=[1,2,2,3,4,4,5]
print(unique(b))