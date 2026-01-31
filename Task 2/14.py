n=int(input())
c=0
for x in range(2,n+1):
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            break
    else:
        c+=1
print(c)
