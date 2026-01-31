l=float(input())
p=float(input())
a=l*p
d=int(a)%10
print(int(a-d if d<=4 else a+(10-d)))
