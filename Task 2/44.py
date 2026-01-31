d=int(input())
f=0
for i in range(1,d+1):
    f+=10 if i<=5 else 8 if i<=15 else 6
print(f)
