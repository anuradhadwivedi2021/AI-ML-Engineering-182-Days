# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q25. Logical operators.
a = 10
b = 20

print(a > 5 and b > 15)
print(a > 15 or b > 15)
print(not(a > 5))


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q41. Check divisibility by both 5 and 11.

number = int(input("Enter number: "))

result = number % 5 == 0 and number % 11 == 0

print("Divisible by both:", result)


# Q42. Check leap year without if-else.

year = int(input("Enter year: "))

result = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

print("Is Leap Year:", result)


# Q45. Check scholarship eligibility.

marks = float(input("Enter percentage: "))
attendance = float(input("Enter attendance: "))
income = float(input("Enter family income: "))

eligible = marks >= 80 and attendance >= 75 and income <= 300000

print("Scholarship Eligible:", eligible)


