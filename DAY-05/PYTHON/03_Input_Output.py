# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q13. Welcome message.
name = input("Enter name: ")
print("Welcome", name)

# Q14. Sum of two numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a + b)

# Q15. Area of rectangle.
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area:", length * width)

# Q16. Area of circle.
radius = float(input("Enter radius: "))
print("Area:", 3.14159 * radius ** 2)

# Q17. Calculate percentage.
m1 = float(input("Subject 1: "))
m2 = float(input("Subject 2: "))
m3 = float(input("Subject 3: "))
m4 = float(input("Subject 4: "))
m5 = float(input("Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
print("Total:", total)
print("Percentage:", total / 500 * 100)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q34. Convert seconds into hours, minutes and seconds.

seconds = int(input("Enter total seconds: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining = seconds % 60

print(hours, "Hours")
print(minutes, "Minutes")
print(remaining, "Seconds")


# Q40. Convert days into years, weeks and days.
# Assume one year contains 365 days.

days = int(input("Enter total days: "))

years = days // 365
remaining = days % 365

weeks = remaining // 7
days = remaining % 7

print("Years:", years)
print("Weeks:", weeks)
print("Days:", days)


