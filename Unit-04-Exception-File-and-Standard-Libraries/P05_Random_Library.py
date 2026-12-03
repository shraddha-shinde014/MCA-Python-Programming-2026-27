import random

num = random.randint(1, 100)

print("Random Number:", num)

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Random Fruit:", random.choice(fruits))

random.shuffle(fruits)

print("Shuffled List:", fruits)