n=int(input("Enter Your Array Size :"))


a=[]

b=[]

c=[]


print("Enter First Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)



print("Enter Second Array's Elemnt :")


for i in range(n):
    y=int(input(f"a[{i}]"))
    b.append(y)


for i in range(n):
    c.append(a[i]+b[i])



print("Total of Array is :",c)