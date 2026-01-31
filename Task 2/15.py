a=int(input())
if a<1000:
    print(a)
elif a<3000:
    print(int(a*0.9))
elif a<5000:
    print(int(a*0.8))
else:
    print(int(a*0.7))
