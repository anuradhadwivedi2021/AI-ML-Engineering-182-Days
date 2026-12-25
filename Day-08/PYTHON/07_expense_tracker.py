budget = 15000
total = 0

for day in range(1, 31):
    expense = float(input(f"Day {day} expense: "))

    while expense < 0:
        expense = float(input("Enter valid expense: "))

    total += expense

remaining = budget - total

print("Total Expenses:", total)
print("Average Daily Expense:", round(total / 30, 2))

if remaining > 0:
    print("Remaining Budget:", remaining)
elif remaining == 0:
    print("Budget Fully Used")
else:
    print("Budget Exceeded By:", abs(remaining))
