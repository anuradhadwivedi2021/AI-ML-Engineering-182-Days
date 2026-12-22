# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q18. Integer to float.
a = float(25)
print(a, type(a))

# Q19. Float to integer.
b = int(25.75)
print(b, type(b))

# Q20. String to integer.
c = int("100")
print(c, type(c))

# Q21. Integer to string.
d = str(500)
print(d, type(d))

# Q22. Implicit and explicit casting.
a = 10 + 5.5
print(a, type(a))

b = int("50")
print(b, type(b))


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q39. Separate integer and fractional parts.

number = float(input("Enter a positive decimal number: "))

integer_part = int(number)
fractional_part = number - integer_part

print("Integer Part:", integer_part)
print("Fractional Part:", round(fractional_part, 6))


