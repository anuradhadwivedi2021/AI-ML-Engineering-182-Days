# Day 11 - Python List
# Date: 29 December 2026

# Definition:
# A list is an ordered and mutable collection
# that allows duplicate values.

numbers = [10, 25, 30, 45, 60, 75, 90]

# Q1. Find the sum of all even numbers
# without using sum().

total = 0

for num in numbers:
    if num % 2 == 0:
        total += num

print("Even Sum:", total)


# Q2. Find the largest number without max().

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest:", largest)


# Q3. Find the smallest number without min().

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest:", smallest)


# Q4. Remove duplicate elements from a list.

values = [10, 20, 10, 30, 20, 40]
unique = []

for num in values:
    if num not in unique:
        unique.append(num)

print("Unique List:", unique)


# Q5. Reverse a list without reverse().

result = []

for num in numbers:
    result.insert(0, num)

print("Reversed List:", result)
