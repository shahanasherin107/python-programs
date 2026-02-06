def sort_and_remove_duplicates(lst, n):
    # -------- SORTING (pure logic) --------
    for i in range(n):
        for j in range(i + 1, n):
            if lst[i] > lst[j]:
                temp = lst[i]
                lst[i] = lst[j]
                lst[j] = temp

    # -------- REMOVE DUPLICATES --------
    unique = [0] * n
    k = 0

    for i in range(n):
        found = False
        for j in range(k):
            if lst[i] == unique[j]:
                found = True
                break
        if found == False:
            unique[k] = lst[i]
            k = k + 1

    return unique, k   # ✅ return values


# -------- USER INPUT --------
n = int(input("Enter number of elements: "))

lst = [0] * n
for i in range(n):
    lst[i] = int(input("Enter element: "))

# -------- FUNCTION CALL --------
unique, k = sort_and_remove_duplicates(lst, n)

# -------- PRINT RESULT --------
print("Sorted list without duplicates:")
for i in range(k):
    print(unique[i], end=" ")
