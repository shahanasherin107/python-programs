n = int(input("Enter number of rows: "))
print("tiangle")
for i in range(1, n + 1):
    # printing spaces
    for space in range(n - i):
        print(" ", end="")

    # printing stars
    for star in range(2 * i - 1):
        print("*", end="")

    print()


# Inverted Pyramid
print("inverted triangle")
for i in range(n - 1, 0, -1):
    for space in range(n - i):
        print(" ", end="")
    for star in range(2 * i - 1):
        print("*", end="")
    print()
