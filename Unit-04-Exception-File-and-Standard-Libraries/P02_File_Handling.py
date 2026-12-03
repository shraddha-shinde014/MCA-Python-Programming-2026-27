# Write mode

f = open("student.txt", "w")

name = input("Enter student name: ")
roll = input("Enter roll number: ")

f.write("Name: " + name + "\n")
f.write("Roll Number: " + roll + "\n")

f.close()


# Read mode

f = open("student.txt", "r")

print("File Contents:")
print(f.read())

f.close()


# Append mode

f = open("student.txt", "a")

f.write("New Student Record\n")

f.close()


# Read line by line

f = open("student.txt", "r")

print("Reading Lines:")

for line in f:
    print(line.strip())

f.close()