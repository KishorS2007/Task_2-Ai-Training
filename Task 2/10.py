n=int(input())
x=n
r=0
while n>0:
    r=r*10+n%10
    n//=10
print("YES" if r==x else "NO")
