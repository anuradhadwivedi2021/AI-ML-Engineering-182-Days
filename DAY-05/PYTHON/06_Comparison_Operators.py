# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q24. Comparison operators.
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q43. Check three-digit palindrome number.

number = int(input("Enter a three-digit positive number: "))

a = number // 100
b = (number // 10) % 10
c = number % 10

reverse = c * 100 + b * 10 + a

print("Is Palindrome:", number == reverse)


# Q44. Check three-digit Armstrong number.

number = int(input("Enter a three-digit positive number: "))

a = number // 100
b = (number // 10) % 10
c = number % 10

result = a ** 3 + b ** 3 + c ** 3

print("Is Armstrong Number:", number == result)


