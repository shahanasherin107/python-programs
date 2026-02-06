num = int(input("Enter a number: "))
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
for i in range(start,end+1):
     print(f"{num} x {i} = {num * i}")