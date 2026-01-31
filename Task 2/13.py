n=int(input())
x=n
s=0
while n>0:
    d=n%10
    f=1
    for i in range(1,d+1):
        f*=i
    s+=f
    n//=10
print("STRONG" if s==x else "NOT STRONG")
