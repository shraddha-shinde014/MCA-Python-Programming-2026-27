def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b=1):
    return a / b


x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("Addition:", add(x, y))
print("Subtraction:", subtract(a=x, b=y))
print("Multiplication:", multiply(x, y))
print("Division:", divide(a=x, b=y))
print("Default Division:", divide(x))