def square_digits(num):
    while num > 0:
        digit = num % 10
        print(digit * digit)
        num = num // 10


# User input
n = int(input("Enter a number: "))
square_digits(n)
