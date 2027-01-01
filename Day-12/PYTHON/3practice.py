# Python Operators - Revision Practice

# Q1. Arithmetic operators
a = int(input("First number: "))
b = int(input("Nonzero second number: "))

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# Q2. Comparison operators
a = int(input("First number: "))
b = int(input("Second number: "))

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

# Q3. Assignment operators
x = 100
x += 20
print(x)
x -= 10
print(x)
x *= 2
print(x)
x /= 5
print(x)
x %= 3
print(x)

# Q4. Logical operators
age = int(input("Age: "))
nationality = input("Nationality: ").lower()

print(age >= 18 and nationality == "indian")

# Q5. Membership operators
languages = ["Python", "Java", "C", "C++", "JavaScript"]
language = input("Enter language: ")

print(language in languages)
print(language not in languages)

# Q6. Identity operators
a = [10, 20, 30]
b = [10, 20, 30]

print(a == b)
print(a is b)
print(a is not b)

# Q7. Bitwise operators
a = int(input("First number: "))
b = int(input("Second number: "))

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)

# Q8. Divisibility by 3 and 5
num = int(input("Number: "))
print(num % 3 == 0 and num % 5 == 0)

# Q9. Fictional loan eligibility exercise
age = int(input("Age: "))
salary = float(input("Salary: "))
score = int(input("Credit score: "))

print(age >= 21 and salary >= 25000 and score >= 700)

# Q10. AI model performance
accuracy = float(input("Accuracy: "))
precision = float(input("Precision: "))
recall = float(input("Recall: "))

print(accuracy >= 90 and precision >= 85 and recall >= 85)
