n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)


print("That Number which is divisible by 3 :")

for i in a:
    if i%3==0:
        print(i)