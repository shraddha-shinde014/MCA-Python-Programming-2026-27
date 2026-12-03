name = input("Enter full name: ")
email = input("Enter email: ")
mobile = input("Enter mobile number: ")

parts = name.split()

first_name = parts[0]
last_name = parts[-1]

print("First Name:", first_name)
print("Last Name:", last_name)

print("Reverse Name:", name[::-1])

email_parts = email.split("@")

username = email_parts[0]
domain = email_parts[1]

print("Username:", username)
print("Domain:", domain)

print("Last Four Digits:", mobile[-4:])

print("First Character:", name[0])
print("Last Character:", name[-1])

print(f"Name: {name}")
print("Email: {}".format(email))
print("Mobile: %s" % mobile)