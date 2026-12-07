n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)


print("Maximum Number is :",max(a))
print("Minimun Number is :",min(a))
