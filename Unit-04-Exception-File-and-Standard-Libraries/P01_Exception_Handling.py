try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Division:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

else:
    print("No exception occurred")

finally:
    print("Program completed")


# IndexError example

try:
    numbers = [10, 20, 30]
    index = int(input("Enter list index: "))
    print(numbers[index])

except IndexError:
    print("Invalid list index")

except ValueError:
    print("Enter a valid index")


# Raise example

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("Age must be 18 or above")

    print("Eligible")

except ValueError as e:
    print(e)