b=int(input())
d=int(input())
if b<20:
    print(0)
else:
    c=0
    while b>=20:
        b-=d
        c+=1
    print(c)
