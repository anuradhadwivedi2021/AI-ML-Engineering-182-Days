# Q1. Positive, Negative or Zero

num = int(input("Enter number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# Q2. Even or Odd

num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# Q3. Largest of Three Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Q4. Pass or Fail

marks = float(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")


# Q5. Grade Calculator

marks = float(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("A+")
elif marks >= 80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 35:
    print("D")
else:
    print("Fail")


# Q6. Leap Year Checker

year = int(input("Enter year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# Q7. Simple Calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operator = input("Enter operator: ")

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
elif operator == "%":
    if b != 0:
        print(a % b)
    else:
        print("Cannot calculate modulus by zero")
else:
    print("Invalid operator")


# Q8. Triangle Validation

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a > 0 and b > 0 and c > 0 and a+b > c and a+c > b and b+c > a:
    if a == b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")
else:
    print("Invalid Triangle")


# Q9. Shopping Discount System

amount = float(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid amount")
else:
    if amount >= 5000:
        discount = 20
    elif amount >= 3000:
        discount = 15
    elif amount >= 1000:
        discount = 10
    else:
        discount = 0

    discount_amount = amount * discount / 100
    final_amount = amount - discount_amount

    print("Original Amount:", amount)
    print("Discount:", discount_amount)
    print("Final Amount:", final_amount)


# Q10. AI Model Evaluation System

accuracy = float(input("Enter accuracy: "))

if accuracy < 0 or accuracy > 100:
    print("Invalid Input")
elif accuracy >= 95:
    print("Excellent")
elif accuracy >= 85:
    print("Good")
elif accuracy >= 70:
    print("Average")
else:
    print("Needs Improvement")