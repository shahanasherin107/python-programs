# -------- PROGRAM 1: CREATE & ADD MARKS --------
marks = {}

marks["Maths"] = int(input("Enter Maths marks: "))
marks["English"] = int(input("Enter English marks: "))
marks["Science"] = int(input("Enter Science marks: "))

print("\nSubject Marks:")
for s in marks:
    print(s, ":", marks[s])


# -------- PROGRAM 2: TOTAL MARKS --------
total = 0
for s in marks:
    total = total + marks[s]

print("Total Marks:", total)


# -------- PROGRAM 3: UPDATE MARKS --------
marks["Maths"] = int(input("\nEnter new Maths marks: "))


# -------- PROGRAM 4: DELETE A SUBJECT --------
del marks["English"]


# -------- PROGRAM 5: FINAL DISPLAY --------
print("\nFinal Dictionary:")
for s in marks:
    print(s, ":", marks[s])
