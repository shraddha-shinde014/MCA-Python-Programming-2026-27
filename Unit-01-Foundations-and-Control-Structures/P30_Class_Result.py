n = int(input("Enter number of students: "))

marks_list = []

for i in range(n):
    marks = float(input("Enter marks of student: "))
    marks_list.append(marks)

total = sum(marks_list)
average = total / n

highest = max(marks_list)
lowest = min(marks_list)

passed = 0
failed = 0
above_75 = 0

for marks in marks_list:

    if marks >= 40:
        passed = passed + 1
    else:
        failed = failed + 1

    if marks > 75:
        above_75 = above_75 + 1

print("Class Average:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Passed Students:", passed)
print("Failed Students:", failed)
print("Students Above 75%:", above_75)