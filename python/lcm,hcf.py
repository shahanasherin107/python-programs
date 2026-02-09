# Program to find HCF and LCM using pure logic

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# ---------- FIND HCF ----------
x = a
y = b

while x != y:
    if x > y:
        x = x - y
    else:
        y = y - x

hcf = x   # or y

# ---------- FIND LCM ----------
lcm = (a * b) // hcf

# ---------- OUTPUT ----------
print("HCF =", hcf)
print("LCM =", lcm)
