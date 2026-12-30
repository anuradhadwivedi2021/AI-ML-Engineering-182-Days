# Topic 2: Input/Output and Type Casting

# Q1. Accept and display personal information.

name = input("Enter name: ")
age = int(input("Enter age: "))
city = input("Enter city: ")

print(name, age, city)


# Q2. Accept two integers and calculate their sum.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum:", a + b)


# Q3. Convert an integer into a float.

num = int(input("Enter an integer: "))
result = float(num)

print(result, type(result))


# Q4. Convert a float into an integer.

num = float(input("Enter a float value: "))
result = int(num)

print("Original:", num)
print("Converted:", result)


# Q5. Accept two numbers in a single line.

a, b = map(int, input("Enter two numbers: ").split())

print("Sum:", a + b)
print("Product:", a * b)


# Q6. Calculate total marks and percentage.

name = input("Enter student name: ")

m1 = float(input("Subject 1: "))
m2 = float(input("Subject 2: "))
m3 = float(input("Subject 3: "))
m4 = float(input("Subject 4: "))
m5 = float(input("Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
percentage = (total / 500) * 100

print("Student:", name)
print("Total Marks:", total)
print("Percentage:", percentage)


# Q7. Convert Celsius into Fahrenheit.

celsius = float(input("Enter temperature: "))

fahrenheit = (celsius * 9 / 5) + 32

print("Fahrenheit:", fahrenheit)


# Q8. Convert age into months, weeks and days.

age = int(input("Enter your age: "))

months = age * 12
weeks = age * 52
days = age * 365

print("Months:", months)
print("Approximate Weeks:", weeks)
print("Approximate Days:", days)


# Q9. Employee Salary Calculator.

name = input("Enter employee name: ")
salary = float(input("Enter basic salary: "))
bonus = float(input("Enter bonus: "))
deduction = float(input("Enter deductions: "))

final_salary = salary + bonus - deduction

print("Employee:", name)
print("Final Salary:", final_salary)


# Q10. Shopping Bill Calculator.

product = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))

total = price * quantity
discount_amount = total * discount / 100
final_amount = total - discount_amount

print(f"Product: {product}")
print(f"Total Amount: Rs. {total:.2f}")
print(f"Discount: Rs. {discount_amount:.2f}")
print(f"Final Amount: Rs. {final_amount:.2f}")