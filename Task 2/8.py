n=int(input())
m=10**9
for _ in range(n):
    x=int(input())
    if x<m:
        m=x
print(m)
