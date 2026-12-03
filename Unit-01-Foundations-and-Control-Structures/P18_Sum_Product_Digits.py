num = int(input("Enter a number: "))

sum_digits = 0
product = 1

while num > 0:
    digit = num % 10

    sum_digits = sum_digits + digit
    product = product * digit

    num = num // 10

print("Sum of Digits:", sum_digits)
print("Product of Digits:", product)