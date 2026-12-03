data = float(input("Enter data usage in GB: "))

if data <= 1:
    bill = 50

elif data <= 3:
    bill = 100

elif data <= 5:
    bill = 150

else:
    bill = 200

print("Data Used:", data, "GB")
print("Total Bill:", bill)