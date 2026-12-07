n=int(input("Enter Your Array Size :"))


a=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)


sum=0

for i in a:
    sum=sum+i

print("Total Number is :",sum)


average=sum/n


print("Average is :",average)