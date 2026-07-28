n = int(input("Enter the number of elements: "))

numbers = []
c = 0

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

for i in range(n):
    if numbers[i] % 2 == 0:
        c += 1

print("Count of even numbers is", c)