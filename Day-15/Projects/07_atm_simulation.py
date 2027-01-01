balance = 10000

while True:
    amount = int(input("Enter withdrawal amount: "))

    if amount == 0:
        print("Thank you!")
        break
    elif amount < 0:
        print("Invalid amount")
    elif amount % 100 != 0:
        print("Enter a multiple of 100")
    elif amount > balance:
        print("Insufficient balance")
    else:
        balance -= amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)

