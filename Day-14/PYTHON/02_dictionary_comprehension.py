# Dictionary Comprehension

# Q1. Create a dictionary of numbers and squares.
squares = {i: i ** 2 for i in range(1, 6)}
print(squares)

# Q2. Create a dictionary of numbers and cubes.
cubes = {i: i ** 3 for i in range(1, 6)}
print(cubes)

# Q3. Store names and their lengths.
names = ["Anu", "Priya", "Rahul"]
lengths = {name: len(name) for name in names}
print(lengths)

# Q4. Find students who passed.
marks = {"Anu": 85, "Priya": 30, "Rahul": 70}

passed = {name: score for name, score in marks.items()
          if score >= 35}

print(passed)

# Q5. Increase employee salaries by 10 percent.
salary = {"Anu": 20000, "Rahul": 30000}

updated = {name: pay * 1.10 for name, pay in salary.items()}
print(updated)
