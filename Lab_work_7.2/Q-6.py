n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)


print("Even Numbers :")

for i in a:
    if i%2==0:
        print(i)

print("Odd Numbers :")

for i in a:
    if i%2!=0:
        print(i)