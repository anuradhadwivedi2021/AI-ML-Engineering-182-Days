# List Comprehension

# Q1. Create a list of numbers from 1 to 10.
numbers = [i for i in range(1, 11)]
print(numbers)

# Q2. Find squares of numbers.
squares = [i ** 2 for i in range(1, 11)]
print(squares)

# Q3. Find even numbers.
even = [i for i in numbers if i % 2 == 0]
print(even)

# Q4. Find odd numbers.
odd = [i for i in numbers if i % 2 != 0]
print(odd)

# Q5. Convert names to uppercase.
names = ["anu", "priya", "rahul"]
result = [name.upper() for name in names]
print(result)
