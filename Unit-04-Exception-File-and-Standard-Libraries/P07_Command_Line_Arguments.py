import sys

if len(sys.argv) != 4:
    print("Usage: python P07_Command_Line_Arguments.py num1 operator num2")
else:
    a = float(sys.argv[1])
    operator = sys.argv[2]
    b = float(sys.argv[3])

    if operator == "+":
        print("Result:", a + b)

    elif operator == "-":
        print("Result:", a - b)

    elif operator == "*":
        print("Result:", a * b)

    elif operator == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero")

    else:
        print("Invalid Operator")