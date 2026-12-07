n=int(input("Enter Number for Array"))

a=[]

b=[]

print("Enter Element for Array :")

for i in range(n):
  x=int(input(f"a[{i}]"))
  a.append(x)

for i in range(n):
  b.append(a[i]*2)

print("Multiplied Number is :",b)

