# Decimal to Binary, Octal and Hexadecimal (Pure Logic)

num = int(input("Enter a decimal number: "))

# ---------- DECIMAL TO BINARY ----------
temp = num
binary = ""

if temp == 0:
    binary = "0"
else:
    while temp > 0:
        rem = temp % 2
        binary = str(rem) + binary
        temp = temp // 2

# ---------- DECIMAL TO OCTAL ----------
temp = num
octal = ""

if temp == 0:
    octal = "0"
else:
    while temp > 0:
        rem = temp % 8
        octal = str(rem) + octal
        temp = temp // 8

# ---------- DECIMAL TO HEXADECIMAL ----------
temp = num
hexadecimal = ""

if temp == 0:
    hexadecimal = "0"
else:
    while temp > 0:
        rem = temp % 16

        if rem < 10:
            hexadecimal = str(rem) + hexadecimal
        else:
            if rem == 10:
                hexadecimal = "A" + hexadecimal
            elif rem == 11:
                hexadecimal = "B" + hexadecimal
            elif rem == 12:
                hexadecimal = "C" + hexadecimal
            elif rem == 13:
                hexadecimal = "D" + hexadecimal
            elif rem == 14:
                hexadecimal = "E" + hexadecimal
            elif rem == 15:
                hexadecimal = "F" + hexadecimal

        temp = temp // 16

# ---------- OUTPUT ----------
print("Binary       :", binary)
print("Octal        :", octal)
print("Hexadecimal  :", hexadecimal)
