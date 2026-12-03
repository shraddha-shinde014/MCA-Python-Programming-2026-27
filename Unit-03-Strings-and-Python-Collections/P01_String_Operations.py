text = input("Enter a sentence: ")

print("Length:", len(text))
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("After Strip:", text.strip())

old = input("Enter word to replace: ")
new = input("Enter new word: ")

print("Replace:", text.replace(old, new))

ch = input("Enter character to count: ")
print("Count:", text.count(ch))

start = input("Enter starting text: ")
end = input("Enter ending text: ")

print("Starts With:", text.startswith(start))
print("Ends With:", text.endswith(end))

s1 = "Hello"
s2 = "Python"

print("Concatenation:", s1 + " " + s2)
print("Repetition:", s1 * 3)

word = input("Enter word to search: ")
print("Membership:", word in text)