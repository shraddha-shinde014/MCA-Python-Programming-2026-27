correct_pin = 1234

pin = int(input("Enter ATM PIN: "))
balance = float(input("Enter account balance: "))

if pin == correct_pin:

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid Amount")

    elif amount <= balance:
        balance = balance - amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)

    else:
        print("Insufficient Balance")

else:
    print("Incorrect PIN")