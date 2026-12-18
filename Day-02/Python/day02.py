# ==========================================
# Day 02 - Python Programming
# Author: Anuradha Dwivedi
# Date: 18 December 2026
# Topic: Arithmetic and Comparison Operators
# ==========================================


# Q1. Simple Calculator

print("\nQ1. Simple Calculator")

a = int(input("Enter first number: "))
b = int(input("Enter second number (non-zero): "))

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
print("Floor Division =", a // b)
print("Modulus =", a % b)
print("Power =", a ** b)


# Q2. Find Quotient and Remainder

print("\nQ2. Quotient and Remainder")

a = int(input("Enter first number: "))
b = int(input("Enter second number (non-zero): "))

quotient = a // b
remainder = a % b

print("Quotient =", quotient)
print("Remainder =", remainder)


# Q3. Calculate Square and Cube

print("\nQ3. Square and Cube")

num = int(input("Enter a number: "))

square = num ** 2
cube = num ** 3

print("Square =", square)
print("Cube =", cube)


# Q4. Comparison Operators

print("\nQ4. Comparison Operators")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Greater Than =", a > b)
print("Less Than =", a < b)
print("Equal To =", a == b)
print("Not Equal To =", a != b)
print("Greater Than or Equal To =", a >= b)
print("Less Than or Equal To =", a <= b)


# Q5. Student Result Eligibility

print("\nQ5. Student Result Eligibility")

sub1 = float(input("Enter first subject marks: "))
sub2 = float(input("Enter second subject marks: "))
sub3 = float(input("Enter third subject marks: "))

# Calculate total, average and percentage

total = sub1 + sub2 + sub3
average = total / 3
percentage = (total / 300) * 100

# Check pass eligibility

eligibility = percentage >= 40

print("Total Marks =", total)
print("Average =", round(average, 2))
print("Percentage =", round(percentage, 2))
print("Pass Eligibility =", eligibility)


# Q6. Convert Minutes into Hours and Minutes

print("\nQ6. Time Conversion")

total_minutes = int(input("Enter total minutes: "))

hours = total_minutes // 60
minutes = total_minutes % 60

print("Hours =", hours)
print("Minutes =", minutes)


# ==========================================
# End of Day 02 - Python Practice
# ==========================================