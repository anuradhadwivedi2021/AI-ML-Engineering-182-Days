stock = 100

while True:
    print("\n1. Add Stock")
    print("2. Sell Product")
    print("3. View Stock")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            stock += quantity
            print("Stock Added")
        else:
            print("Invalid Quantity")

    elif choice == 2:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Invalid Quantity")
        elif quantity > stock:
            print("Insufficient Stock")
        else:
            stock -= quantity
            print("Sale Successful")

    elif choice == 3:
        print("Available Stock:", stock)

    elif choice == 4:
        print("Program Closed")
        break

    else:
        print("Invalid Choice")
