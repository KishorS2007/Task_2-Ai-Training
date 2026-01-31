n=int(input())
s=p=0
p=1
while n>0:
    d=n%10
    s+=d
    p*=d
    n//=10
print("VALID" if s%2==0 and p%3==0 else "INVALID")
