a=int(input())
notes=[500,200,100,50,20,10,1]
c=0
for n in notes:
    c+=a//n
    a%=n
print(c)
