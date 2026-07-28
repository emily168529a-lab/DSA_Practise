n = int(input("Enter the number of elements: "))

numbers = []

for i in range(n):
    numbers.append(int(input()))

search = int(input("Enter the number to search: "))

pos = -1

for i in range(len(numbers)):
    if numbers[i] == search:
        pos = i
        break

print("Position:", pos)