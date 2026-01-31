n=int(input())
s=0
t=n
while n>0:
    s+=n%10
    n//=10
print("ACCESS GRANTED" if 1000<=t<=9999 and s>15 else "ACCESS DENIED")
