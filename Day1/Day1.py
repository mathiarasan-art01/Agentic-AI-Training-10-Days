import math
a="23"
b="46"
print(a+b)
print(" 1 completed............!")

c= int(input("Enter int value: "))
d = float(input("Enter float value: "))
e=c+d
print(e)
print(" 2 completed............!")

for i in range(1,21):
    if (i%2==0):
        print(i)
print(" 3 completed............!")



odd = [i for i in range (1,20) if i%2==1]
print(odd)
print(" 4 completed............!")

sqa = {i : math.sqrt(i) for i in range (1,10)}
print(sqa)
print(" 5 completed............!")


print(list(map(lambda x : x* x,odd)))
print(" 6 completed............!")
