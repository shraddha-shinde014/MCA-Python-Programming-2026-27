x = 100

def display():
    y = 50
    print("Global Variable:", x)
    print("Local Variable:", y)


def change():
    global x
    x = 200
    print("Changed Global Variable:", x)


display()
change()

print("Value of x:", x)


square = lambda n: n * n
cube = lambda n: n * n * n
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

print("Square:", square(5))
print("Cube:", cube(5))
print("Maximum:", maximum(10, 20))
print("Addition:", addition(10, 20))