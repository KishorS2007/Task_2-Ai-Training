n=int(input())
c=0
for i in range(1,n+1):
    x=i
    ok=True
    while x>0:
        if x%10==4:
            ok=False
            break
        x//=10
    if ok:
        c+=1
print(c)
