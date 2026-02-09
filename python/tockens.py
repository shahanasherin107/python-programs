# Topic: Student Marks Program

# student details
name = "Ravi"
roll_no = 101

# marks in subjects
maths = 75
science = 68
english = 72

# calculate total and average
total = maths + science + english
average = total / 3

# display details
print("Student Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total)
print("Average Marks:", average)

# check result
if maths >= 35 and science >= 35 and english >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
