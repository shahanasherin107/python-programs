# Password validation using pure logic

password = input("Enter password: ")

count = 0
has_upper = False
has_lower = False
has_digit = False
has_special = False

# count characters and check conditions
for ch in password:
    count = count + 1

    if ch >= 'A' and ch <= 'Z':
        has_upper = True
    elif ch >= 'a' and ch <= 'z':
        has_lower = True
    elif ch >= '0' and ch <= '9':
        has_digit = True
    elif ch == '@' or ch == '#' or ch == '$' or ch == '%':
        has_special = True

# final check
if count >= 8 and has_upper and has_lower and has_digit and has_special:
    print("Valid Password")
else:
    print("Invalid Password")
