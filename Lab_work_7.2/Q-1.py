n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)


lenngth=0

for i in a:
    lenngth=lenngth+1

print("Length of Array ",lenngth)