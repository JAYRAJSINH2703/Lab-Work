n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)

print("First Five Element :")

for i in range(5):
    print(a[i])


print("Alternative Number :")

for i in range(0,a[i],2):
    print(a[i])