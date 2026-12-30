# Day 12/182 - AI/ML Engineering Journey
# Date: 30 December 2026
# Topic: Variables and Data Types

# Q1. Store and display personal information.

name = "Anuradha"
age = 21
city = "Pune"
qualification = "BCS"

print(name, age, city, qualification)


# Q2. Create five variables of different data types.

a = 100
b = 25.5
c = "Python"
d = True
e = 3 + 4j

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))


# Q3. Assign the same value to three variables.

a = b = c = 50

print(a, b, c)


# Q4. Assign different values in a single statement.

a, b, c = 10, 20, 30

print(a, b, c)


# Q5. Swap two variables without a third variable.

a = 10
b = 20

a, b = b, a

print("After swapping:", a, b)


# Q6. Reassign a variable to different data types.

x = 100
print(x, type(x))

x = "Python"
print(x, type(x))

x = 25.5
print(x, type(x))


# Q7. Create an employee information profile.

employee_name = "Anuradha"
employee_id = 101
salary = 35000.50
department = "AI/ML"
is_employed = True

print("Employee Name:", employee_name)
print("Employee ID:", employee_id)
print("Salary:", salary)
print("Department:", department)
print("Employment Status:", is_employed)


# Q8. Create a None type variable and reassign it.

value = None

print(value, type(value))

value = 100

print(value, type(value))


# Q9. Create product information and display data types.

product_id = 501
product_name = "Laptop"
price = 45000.50
quantity = 10
in_stock = True

print(product_id, type(product_id))
print(product_name, type(product_name))
print(price, type(price))
print(quantity, type(quantity))
print(in_stock, type(in_stock))


# Q10. Create an AI model information report.

model_name = "Random Forest"
accuracy = 98.50
dataset_size = 10000
training_time = 25.6
is_deployed = False

print("AI Model Information")
print("Model Name:", model_name)
print("Accuracy:", accuracy, "%")
print("Dataset Size:", dataset_size)
print("Training Time:", training_time, "seconds")
print("Deployment Status:", is_deployed)