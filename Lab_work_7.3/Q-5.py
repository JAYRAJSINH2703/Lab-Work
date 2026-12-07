n=int(input("Enter Your Array Size :"))


a=[]

b=[]


print("Enter Array's Elemnt :")

for i in range (n):
    x=int(input(f"a[{i}]"))
    a.append(x)

sum=0                      

for i in a:
    sum=sum+i
    b.append(sum)

print(b)
    