# Creating empty tuple
t = ()

# Taking number of elements
n = int(input("Enter number of elements: "))

# Adding elements to tuple
for i in range(n):
    x = input("Enter element: ")
    t = t + (x,)

# Display tuple
print("Tuple:", t)

# Access first element
print("First element:", t[0])

# Traverse tuple
print("All elements:")
for item in t:
    print(item)

# Find length without len()
count = 0
for item in t:
    count = count + 1
print("Length of tuple:", count)

# Add one more element
y = input("Enter one more element to add: ")
t = t + (y,)

print("Updated tuple:", t)
