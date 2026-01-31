n=input().strip()
m=len(n)//2
s1=sum(int(x) for x in n[:m])
s2=sum(int(x) for x in n[m:])
print("BALANCED" if s1==s2 else "NOT BALANCED")
