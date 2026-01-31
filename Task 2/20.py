n=input()
s=set(n)
for i in range(10):
    if str(i) not in s:
        print(i)
        break
