num=int(input("Enter the that you want to enter Number :"))

numlist=[]

for i in range(num):

    num=int(input(f"Enter the number {i+1}:"))

    numlist.append(num)


print(sorted(numlist))

print(sorted(numlist,reverse=True))

print(numlist[::-1])