n=int(input())
f=False
x=n
while n>0:
    if n%10==0:
        f=True
    n//=10
print("OPEN" if f and x%10==5 else "LOCKED")
