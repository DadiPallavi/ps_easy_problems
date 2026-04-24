def remove_falsy(a):
    r=[]
    for i in a:
        if i:
            r.append(i)
    return r
p=[0, 1, False, 2, '', 3]
print(remove_falsy(p))