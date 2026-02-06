n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    arr.append(int(input("Enter element: ")))

largest = arr[0]

for i in range(n):
    if arr[i] > largest:
        largest = arr[i]

print("Largest element:", largest)
