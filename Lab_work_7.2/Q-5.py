n=int(input("Enter Your Array Size :"))


a=[]

print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)

m=int(input("Enter Number :"))

if m in a:
    print("Number is Found ")
else:
    print("Number is Not Found")