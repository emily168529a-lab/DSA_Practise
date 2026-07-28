n=[]

print("Enter 5 numbers")
for i in range(5):
    num=int(input())
    n.append(num)

maxi=n[0]

for num in n:
   if num>maxi:
       maxi=num

print("Maximum number is=",maxi)
