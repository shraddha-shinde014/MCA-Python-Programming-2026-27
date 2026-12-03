n = int(input("Enter number of elements: "))

numbers = []

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

print("Original List:", numbers)

pos = int(input("Enter position to insert: "))
value = int(input("Enter value: "))
numbers.insert(pos, value)

print("After Insert:", numbers)

remove_value = int(input("Enter value to remove: "))

if remove_value in numbers:
    numbers.remove(remove_value)

print("After Remove:", numbers)

ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)

print("Ascending:", ascending)
print("Descending:", descending)

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

print("Concatenation:", numbers + [100, 200])
print("Repetition:", numbers * 2)
print("First Element:", numbers[0])

search = int(input("Enter number to search: "))
print("Membership:", search in numbers)

even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]

print("Even Numbers:", even)
print("Odd Numbers:", odd)
print("Squares:", squares)

numbers.append(50)
numbers.extend([60, 70])
numbers.insert(0, 10)

print("After Append, Extend, Insert:", numbers)

numbers.pop()
numbers.sort()
numbers.reverse()

print("Final List:", numbers)