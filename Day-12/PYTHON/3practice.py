# Q1. Arithmetic Operators
# Assume the second number is nonzero.

a = int(input("Enter first number: "))
b = int(input("Enter nonzero second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# Q2. Comparison Operators

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)


# Q3. Assignment Operators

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


# Q4. Logical Operators

age = int(input("Enter age: "))
nationality = input("Enter nationality: ").strip().lower()

eligible = age >= 18 and nationality == "indian"

print("Condition satisfied:", eligible)


# Q5. Membership Operators

languages = ["Python", "Java", "C", "C++", "JavaScript"]

language = input("Enter programming language: ")

print(language in languages)
print(language not in languages)


# Q6. Identity Operators

a = [10, 20, 30]
b = [10, 20, 30]

print(a == b)
print(a is b)
print(a is not b)


# Q7. Bitwise Operators

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)


# Q8. Divisibility Check

num = int(input("Enter number: "))

result = num % 5 == 0 and num % 3 == 0

print("Divisible by both 5 and 3:", result)


# Q9. Fictional Loan Eligibility Exercise

age = int(input("Enter age: "))
salary = float(input("Enter monthly salary: "))
credit_score = int(input("Enter credit score: "))

eligible = (
    age >= 21
    and salary >= 25000
    and credit_score >= 700
)

print("Eligible:", eligible)


# Q10. AI Model Performance Check

accuracy = float(input("Enter accuracy percentage: "))
precision = float(input("Enter precision percentage: "))
recall = float(input("Enter recall percentage: "))

result = accuracy >= 90 and precision >= 85 and recall >= 85

print("Performance criteria satisfied:", result)