n=int(input())
s=0
t=n
while n>0:
    s+=n%10
    n//=10
print("VALID" if s%3==0 and t%10%2==0 else "INVALID")
