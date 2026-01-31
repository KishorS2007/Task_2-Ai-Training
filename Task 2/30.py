b=int(input())
r=0.03 if b<10000 else 0.05 if b<=50000 else 0.07
print(b*r/12)
