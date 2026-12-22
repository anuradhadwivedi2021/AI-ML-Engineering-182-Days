# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q27. Bitwise operators.
a = 5
b = 3

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q46. Swap two integers using XOR.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a ^= b
b ^= a
a ^= b

print("a =", a)
print("b =", b)


# Q47. Check odd or even using bitwise operators.

number = int(input("Enter number: "))

print("Is Odd:", (number & 1) == 1)
print("Is Even:", (number & 1) == 0)


# Q48. Multiply and divide by 8 using bitwise operators.

number = int(input("Enter a non-negative integer: "))

print("Multiplication:", number << 3)
print("Integer Division:", number >> 3)


