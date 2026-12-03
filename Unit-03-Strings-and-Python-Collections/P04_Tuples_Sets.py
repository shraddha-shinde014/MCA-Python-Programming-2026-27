roll_numbers = (101, 102, 103, 104, 105)

print("Tuple:", roll_numbers)
print("Indexing:", roll_numbers[0])
print("Slicing:", roll_numbers[1:4])

new_tuple = roll_numbers + (106, 107)
print("Concatenation:", new_tuple)


course1 = {101, 102, 103, 104}
course2 = {103, 104, 105, 106}

print("Union:", course1 | course2)
print("Intersection:", course1 & course2)
print("Difference:", course1 - course2)
print("Symmetric Difference:", course1 ^ course2)

print("Subset:", {103, 104}.issubset(course1))
print("Superset:", course1.issuperset({101, 102}))

course1.add(107)
course1.remove(101)

print("Updated Set:", course1)

even_squares = {x * x for x in range(1, 11) if x % 2 == 0}

print("Squares of Even Numbers:", even_squares)