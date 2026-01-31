h=int(input())
m=int(input())
x=int(input())
m+=x
h=(h+m//60)%24
m%=60
print(h,m)
