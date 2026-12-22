# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q29. Identity operators.
a = [10, 20]
b = a
c = [10, 20]

print(a is b)
print(a is c)
print(a is not c)
print(a == c)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q51. Demonstrate equality and identity operators.

a = [10, 20, 30]
b = [10, 20, 30]
c = a

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)

c[0] = 100

print("a:", a)
print("b:", b)
print("c:", c)


