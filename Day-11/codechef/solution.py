# Custom competitive programming practice.

# Q1. Count positive, negative and zero values.

numbers = [10, -5, 0, 20, -8, 0, 15]

positive = 0
negative = 0
zero = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)


# Q2. Count distinct numbers in a list.

numbers = [1, 2, 2, 3, 4, 4, 5]

unique = set(numbers)

print("Distinct Count:", len(unique))
