total = 0
highest = 0
lowest = 100
qualified = 0
improvement = 0

for i in range(1, 6):
    accuracy = float(input(f"Employee {i} accuracy: "))

    while accuracy < 0 or accuracy > 100:
        accuracy = float(input("Enter valid accuracy: "))

    total += accuracy

    if accuracy > highest:
        highest = accuracy

    if accuracy < lowest:
        lowest = accuracy

    if accuracy >= 90:
        qualified += 1
    else:
        improvement += 1

print("Average Accuracy:", total / 5)
print("Highest Accuracy:", highest)
print("Lowest Accuracy:", lowest)
print("Qualified Employees:", qualified)
print("Needs Improvement:", improvement)
