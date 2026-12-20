# Q1. Arithmetic Operations

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
    print("Floor Division:", num1 // num2)
    print("Modulus:", num1 % num2)
else:
    print("Cannot divide by zero")


# Q2. Area and Perimeter of Rectangle

length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print("Area:", area)
print("Perimeter:", perimeter)


# Q3. Convert Celsius into Fahrenheit

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Temperature in Fahrenheit:", fahrenheit)


# Q4. Swap Two Numbers Without Third Variable

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swapping:", a, b)

a, b = b, a

print("After swapping:", a, b)


# Q5. Calculate Total Marks and Percentage

sub1 = float(input("Enter English marks: "))
sub2 = float(input("Enter Maths marks: "))
sub3 = float(input("Enter Science marks: "))
sub4 = float(input("Enter Hindi marks: "))
sub5 = float(input("Enter Computer marks: "))

total = sub1 + sub2 + sub3 + sub4 + sub5

percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage, "%")