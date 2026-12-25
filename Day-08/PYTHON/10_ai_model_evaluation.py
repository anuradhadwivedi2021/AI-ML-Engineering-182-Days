total = 0
best_accuracy = 0
best_model = 0
qualified = 0

for model in range(1, 6):
    accuracy = float(input(f"Model {model} accuracy: "))

    while accuracy < 0 or accuracy > 100:
        accuracy = float(input("Enter valid accuracy: "))

    total += accuracy

    if model == 1 or accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

    if accuracy >= 90:
        qualified += 1

print("Average Accuracy:", total / 5)
print("Best Model:", best_model)
print("Best Accuracy:", best_accuracy)
print("Models with Accuracy >= 90:", qualified)
