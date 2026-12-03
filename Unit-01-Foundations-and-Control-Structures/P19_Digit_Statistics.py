num = int(input("Enter a number: "))

num = abs(num)

count = 0
largest = 0
smallest = 9

if num == 0:
    count = 1
    largest = 0
    smallest = 0

while num > 0:
    digit = num % 10

    count = count + 1

    if digit > largest:
        largest = digit

    if digit < smallest:
        smallest = digit

    num = num // 10

print("Number of Digits:", count)
print("Largest Digit:", largest)
print("Smallest Digit:", smallest)