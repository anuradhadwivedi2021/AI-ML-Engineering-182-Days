# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q23. Arithmetic operators.
a = 20
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# Q30. Check even number.
number = int(input("Enter number: "))
print("Is Even:", number % 2 == 0)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q31. Calculate final price after discount and GST.

price = float(input("Enter product price: "))
discount = float(input("Enter discount percentage: "))

discount_amount = price * discount / 100
discounted_price = price - discount_amount
gst = discounted_price * 18 / 100
final_price = discounted_price + gst

print("Discount:", discount_amount)
print("GST:", gst)
print("Final Price:", final_price)


# Q33. Calculate compound interest.

p = float(input("Enter principal amount: "))
r = float(input("Enter interest rate: "))
t = int(input("Enter number of years: "))

amount = p * (1 + r / 100) ** t
interest = amount - p

print("Final Amount:", round(amount, 2))
print("Compound Interest:", round(interest, 2))


# Q35. Calculate the number of currency notes.

amount = int(input("Enter amount: "))

n500 = amount // 500
amount %= 500

n200 = amount // 200
amount %= 200

n100 = amount // 100
amount %= 100

n50 = amount // 50
amount %= 50

n20 = amount // 20
amount %= 20

n10 = amount // 10
amount %= 10

print("500 Notes:", n500)
print("200 Notes:", n200)
print("100 Notes:", n100)
print("50 Notes:", n50)
print("20 Notes:", n20)
print("10 Notes:", n10)
print("Remaining Amount:", amount)


# Q36. Extract digits from a three-digit positive number.

number = int(input("Enter a three-digit number: "))

first = number // 100
second = (number // 10) % 10
third = number % 10

print("First Digit:", first)
print("Second Digit:", second)
print("Third Digit:", third)


# Q37. Reverse a three-digit positive number.

number = int(input("Enter a three-digit number: "))

a = number // 100
b = (number // 10) % 10
c = number % 10

reverse = c * 100 + b * 10 + a

print("Reversed Number:", reverse)


# Q38. Calculate sum and product of three digits.

number = int(input("Enter a three-digit number: "))

a = number // 100
b = (number // 10) % 10
c = number % 10

print("Sum:", a + b + c)
print("Product:", a * b * c)


