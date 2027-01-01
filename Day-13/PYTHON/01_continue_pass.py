# Q1. Print numbers from 1 to 10 except 5.

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

# Q2. Print only odd numbers using continue.

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)

# Q3. Demonstrate the pass statement.

for i in range(1, 6):
    if i == 3:
        pass
    print(i)

# Q4. Stop a loop when the number reaches 5.

for i in range(1, 11):
    if i == 5:
        break
    print(i)
