import arithmetic

from arithmetic import add, subtract

from student import student_details, result

print("Addition:", arithmetic.add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", arithmetic.multiply(10, 5))
print("Division:", arithmetic.divide(10, 5))

student_details("Rahul", 101)

marks = [80, 75, 90, 85]
result(marks)