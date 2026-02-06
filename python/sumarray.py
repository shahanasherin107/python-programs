n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    arr.append(int(input("Enter element: ")))

total = 0
for i in range(n):
    total = total + arr[i]

print("Sum of array elements:", total)
