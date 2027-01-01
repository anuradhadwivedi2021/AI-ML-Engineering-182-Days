# Mini Project - Expense Tracker

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Expense name: ")

        try:
            amount = float(input("Amount: "))

            if amount > 0 and amount < float("inf"):
                expenses.append({"name": name, "amount": amount})
                print("Expense added")
            else:
                print("Invalid amount")

        except ValueError:
            print("Enter a valid number")

    elif choice == "2":
        for expense in expenses:
            print(expense["name"], expense["amount"])

    elif choice == "3":
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("Total Expenses:", total)

    elif choice == "4":
        break

    else:
        print("Invalid choice")
