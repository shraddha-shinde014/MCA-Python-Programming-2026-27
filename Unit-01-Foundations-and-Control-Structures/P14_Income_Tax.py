income = float(input("Enter annual income: "))

if income <= 250000:
    tax = 0

elif income <= 500000:
    tax = income * 0.05

elif income <= 1000000:
    tax = income * 0.10

else:
    tax = income * 0.20

print("Annual Income:", income)
print("Tax Payable:", tax)