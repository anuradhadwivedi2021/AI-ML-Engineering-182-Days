# ==========================================================
# 182 DAYS AI/ML ENGINEER JOURNEY
# Author: Anuradha Dwivedi
# Day: 03
# Date: 19 December 2026
# Topic: Python Fundamentals - Chapters 01 to 04
# Total Practice Questions: 10
# ==========================================================


# ==========================================================
# Q1. STUDENT PROFILE GENERATOR
# Accept name, age, course and city from the user.
# Display all information using f-strings.
# ==========================================================

print("\n========== Q1. STUDENT PROFILE ==========")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter your course: ")
city = input("Enter your city: ")

print("\n----- Student Details -----")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"City: {city}")

# Sample Output:
# Name: Anuradha Dwivedi
# Age: 22
# Course: MCA
# City: Pune


# ==========================================================
# Q2. VARIABLES AND CONSTANTS
# Calculate the area of a circle using PI as a constant.
# Formula: Area = PI * radius * radius
# ==========================================================

print("\n========== Q2. AREA OF CIRCLE ==========")

PI = 3.14159

radius = float(input("Enter radius: "))

area = PI * radius ** 2

print(f"Radius: {radius}")
print(f"Area of Circle: {area:.2f}")

# Sample Input: 5
# Expected Output: 78.54


# ==========================================================
# Q3. IDENTIFY PYTHON DATA TYPES
# Create variables of eight different data types.
# Display their values and data types using type().
# ==========================================================

print("\n========== Q3. DATA TYPES ==========")

integer_value = 100
float_value = 25.50
string_value = "Python"
boolean_value = True
list_value = ["Python", "SQL", "Linux"]
tuple_value = (10, 20, 30)
set_value = {10, 20, 30}
dictionary_value = {"name": "Anuradha", "course": "MCA"}

print(integer_value, type(integer_value))
print(float_value, type(float_value))
print(string_value, type(string_value))
print(boolean_value, type(boolean_value))
print(list_value, type(list_value))
print(tuple_value, type(tuple_value))
print(set_value, type(set_value))
print(dictionary_value, type(dictionary_value))

# Data Types:
# int, float, str, bool, list, tuple, set, dict


# ==========================================================
# Q4. LIST OPERATIONS
# Create a list of five subjects.
# Update the second subject and display the updated list.
# ==========================================================

print("\n========== Q4. LIST OPERATIONS ==========")

subjects = [
    "Python",
    "Java",
    "Linux",
    "Mathematics",
    "English"
]

print("Original List:", subjects)

# List indexing starts from zero.
subjects[1] = "SQL"

print("Updated List:", subjects)
print("Total Subjects:", len(subjects))

# Expected Output:
# ['Python', 'SQL', 'Linux', 'Mathematics', 'English']


# ==========================================================
# Q5. TUPLE OPERATIONS
# Create a tuple of five numbers.
# Display the first and last elements.
# ==========================================================

print("\n========== Q5. TUPLE OPERATIONS ==========")

numbers = (10, 20, 30, 40, 50)

print("Tuple:", numbers)
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])
print("Data Type:", type(numbers))

# Expected Output:
# First Element: 10
# Last Element: 50

# Tuples are immutable.


# ==========================================================
# Q6. REMOVE DUPLICATE VALUES
# Create a list containing duplicate values.
# Remove duplicates using set().
# ==========================================================

print("\n========== Q6. REMOVE DUPLICATES ==========")

numbers = [10, 20, 10, 30, 40, 20, 50, 30]

unique_numbers = set(numbers)

print("Original List:", numbers)
print("Unique Numbers:", unique_numbers)
print("Original Count:", len(numbers))
print("Unique Count:", len(unique_numbers))

duplicates = len(numbers) - len(unique_numbers)

print("Duplicate Entries:", duplicates)

# Possible Output:
# Unique Numbers: {10, 20, 30, 40, 50}
# Original Count: 8
# Unique Count: 5
# Duplicate Entries: 3

# Set elements are unique.
# Set output order is not guaranteed.


# ==========================================================
# Q7. EMPLOYEE DICTIONARY
# Create an employee dictionary.
# Update the employee salary and display the information.
# ==========================================================

print("\n========== Q7. EMPLOYEE DICTIONARY ==========")

employee = {
    "employee_id": 101,
    "name": "Rahul",
    "department": "IT",
    "salary": 25000,
    "city": "Pune"
}

print("Original Employee:", employee)

employee["salary"] = 35000

print("\n----- Updated Employee Details -----")
print(f"Employee ID: {employee['employee_id']}")
print(f"Name: {employee['name']}")
print(f"Department: {employee['department']}")
print(f"Salary: Rs. {employee['salary']:.2f}")
print(f"City: {employee['city']}")

# Expected Updated Salary: Rs. 35000.00


# ==========================================================
# Q8. MULTIPLE INPUTS
# Accept three integers in a single line.
# Calculate their sum and average.
# Concepts: input(), split(), map(), int()
# ==========================================================

print("\n========== Q8. MULTIPLE INPUTS ==========")

a, b, c = map(int, input("Enter three numbers: ").split())

total = a + b + c
average = total / 3

print(f"First Number: {a}")
print(f"Second Number: {b}")
print(f"Third Number: {c}")
print(f"Total: {total}")
print(f"Average: {average:.2f}")

# Sample Input: 10 20 30
# Expected Output:
# Total: 60
# Average: 20.00


# ==========================================================
# Q9. SHOPPING BILL GENERATOR
# Accept product name, price and quantity.
# Calculate subtotal, illustrative GST and final bill.
# Concepts: Input, Constants, Arithmetic, F-strings
# ==========================================================

print("\n========== Q9. SHOPPING BILL ==========")

product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

GST_RATE = 0.18

subtotal = price * quantity
gst_amount = subtotal * GST_RATE
total_bill = subtotal + gst_amount

print("\n" + "=" * 40)
print("            SHOPPING BILL")
print("=" * 40)

print(f"Product Name : {product_name}")
print(f"Price        : Rs. {price:.2f}")
print(f"Quantity     : {quantity}")
print(f"Subtotal     : Rs. {subtotal:.2f}")
print(f"GST (18%)    : Rs. {gst_amount:.2f}")
print(f"Total Bill   : Rs. {total_bill:.2f}")

print("=" * 40)

# Sample Input:
# Product: Laptop
# Price: 40000
# Quantity: 2

# Expected Output:
# Subtotal: Rs. 80000.00
# GST: Rs. 14400.00
# Total Bill: Rs. 94400.00

# GST rate is illustrative for practice.


# ==========================================================
# Q10. AI/ML MODEL PERFORMANCE REPORT
# Accept model name, dataset size, accuracy,
# precision and recall.
# Display a formatted AI/ML performance report.
# ==========================================================

print("\n========== Q10. AI/ML MODEL REPORT ==========")

model_name = input("Enter model name: ")
dataset_size = int(input("Enter dataset size: "))

accuracy = float(input("Enter accuracy (0 to 1): "))
precision = float(input("Enter precision (0 to 1): "))
recall = float(input("Enter recall (0 to 1): "))

TRAINING_RATIO = 0.80

training_records = int(dataset_size * TRAINING_RATIO)
testing_records = dataset_size - training_records

print("\n" + "=" * 45)
print("        AI/ML MODEL PERFORMANCE REPORT")
print("=" * 45)

print(f"Model Name       : {model_name}")
print(f"Dataset Size     : {dataset_size}")
print(f"Training Records : {training_records}")
print(f"Testing Records  : {testing_records}")
print(f"Accuracy         : {accuracy:.2%}")
print(f"Precision        : {precision:.2%}")
print(f"Recall           : {recall:.2%}")

print("=" * 45)

# Sample Input:
# Model Name: Random Forest
# Dataset Size: 1000
# Accuracy: 0.95
# Precision: 0.93
# Recall: 0.92

# Expected Output:
# Training Records: 800
# Testing Records: 200
# Accuracy: 95.00%
# Precision: 93.00%
# Recall: 92.00%

# This program displays user-provided model metrics.
# It does not train or evaluate an actual ML model.


# ==========================================================
# DAY 03 LEARNING OUTCOMES
# ==========================================================
# 1. Python variables and constants
# 2. Built-in data types
# 3. List operations
# 4. Tuple operations
# 5. Set operations
# 6. Dictionary operations
# 7. User input and output
# 8. Multiple input handling
# 9. String formatting
# 10. Real-world AI/ML applications
#
# Learning. Practicing. Building. Improving.
# ==========================================================

print("\nDay 03 Python Practice Completed!")

