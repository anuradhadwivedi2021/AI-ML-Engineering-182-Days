# Python Fundamentals - Chapters 01 to 04

**Author:** Anuradha Dwivedi  
**Date:** 19 December 2026  
**Journey:** 182 Days AI/ML Engineer Journey  
**Month 01:** Python From Zero  
**Day:** 03  
**Sprint:** Python Basics

---

## Table of Contents

1. Introduction to Python
2. Variables and Constants
3. Data Types
4. Input and Output
5. Practice Questions
6. Interview Questions
7. Mini Projects

---

# Chapter 01 - Introduction to Python

## 1. What is Python?

Python is a high-level, interpreted, general-purpose programming language known for its simple and readable syntax.

Python was created by Guido van Rossum and first released in 1991.

## 2. Features of Python

- Easy to learn and understand
- High-level programming language
- Interpreted language
- Dynamically typed
- Free and open source
- Cross-platform
- Object-oriented programming support
- Large standard library
- Extensive third-party libraries
- Supports multiple programming paradigms

## 3. Applications of Python

| Application | Examples |
|---|---|
| Web Development | Flask, Django, FastAPI |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow, PyTorch |
| Automation | File processing, repetitive tasks |
| Web Scraping | BeautifulSoup, Scrapy |
| Artificial Intelligence | Chatbots, AI agents |
| Data Visualization | Matplotlib, Plotly |
| Computer Vision | OpenCV |
| Natural Language Processing | NLTK, spaCy |

## 4. Python Installation

1. Download Python from https://www.python.org/
2. Install Python.
3. Select Add Python to PATH when available.
4. Install Visual Studio Code.
5. Install the Python extension in VS Code.
6. Verify the installation.

```bash
python --version
```

## 5. First Python Program

```python
print("Hello World")
print("Welcome to Python")
```

Output:

```text
Hello World
Welcome to Python
```

## 6. Python Syntax

Syntax refers to the rules used to write valid Python programs.

```python
name = "Anuradha"
print(name)
```

## 7. Indentation

Indentation refers to the spaces at the beginning of a code line.

Python uses indentation to define blocks of code.

```python
if 10 > 5:
    print("Ten is greater than five")
```

Incorrect indentation can raise an IndentationError.

## 8. Comments

Comments explain code and are ignored during normal execution.

### Single-line comment

```python
# This is a comment
print("Python")
```

### Multiple comment lines

```python
# This is line one
# This is line two
# This is line three
```

Triple-quoted strings are string literals, not actual comments.

## 9. Python Keywords

Keywords are reserved words that have special meanings in Python.

Examples:

- if
- else
- for
- while
- break
- continue
- pass
- def
- class
- import
- True
- False
- None

```python
import keyword

print(keyword.kwlist)
```

## 10. Python Identifiers

Identifiers are names used to identify variables, functions, classes and other objects.

```python
student_name = "Anuradha"
employee_id = 101
```

Identifiers cannot start with a number or be Python keywords.

## 11. Why Python for AI and Machine Learning?

Python provides powerful libraries for data processing, model development and deployment.

| Library | Purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning |
| TensorFlow | Deep learning |
| PyTorch | Deep learning |
| OpenCV | Computer vision |
| FastAPI | API development |

## 12. Chapter 01 Practice

### Question 1: Print a welcome message.

```python
print("Welcome to my AI/ML Engineer Journey")
```

### Question 2: Display personal information.

```python
print("Name: Anuradha Dwivedi")
print("Course: MCA")
print("Goal: AI/ML Engineer")
```

### Question 3: Write a program using comments.

```python
# Display programming language
print("Python")
```

---

# Chapter 02 - Variables and Constants

## 1. What is a Variable?

A variable is a named reference used to store and access data in a program.

A variable can be reassigned during program execution.

### Syntax

```python
variable_name = value
```

### Example

```python
name = "Anuradha"
age = 22
salary = 25000

print(name)
print(age)
print(salary)
```

Output:

```text
Anuradha
22
25000
```

## 2. Rules for Naming Variables

- Variable names must start with a letter or underscore.
- Variable names cannot start with a number.
- Spaces are not allowed.
- Special characters such as @ and $ are not allowed.
- Python keywords cannot be used as variable names.
- Variable names are case-sensitive.

| Valid | Invalid |
|---|---|
| student_name | student name |
| age | 1age |
| employee1 | employee@ |
| _salary | class |

## 3. Case Sensitivity

```python
name = "Anuradha"
Name = "Priya"

print(name)
print(Name)
```

Output:

```text
Anuradha
Priya
```

## 4. Variable Naming Conventions

| Convention | Example |
|---|---|
| Snake Case | student_name |
| Camel Case | studentName |
| Pascal Case | StudentName |
| Uppercase | MAX_LIMIT |

Snake case is recommended for normal Python variables.

## 5. Single Variable Assignment

```python
age = 22

print(age)
```

Output:

```text
22
```

## 6. Multiple Variable Assignment

```python
name, age, city = "Anuradha", 22, "Pune"

print(name)
print(age)
print(city)
```

Output:

```text
Anuradha
22
Pune
```

## 7. Assigning the Same Value

```python
a = b = c = 100

print(a, b, c)
```

Output:

```text
100 100 100
```

## 8. Variable Reassignment

Reassignment means assigning a new value to an existing variable.

```python
salary = 20000
print(salary)

salary = 30000
print(salary)
```

Output:

```text
20000
30000
```

## 9. Dynamic Typing

Python is dynamically typed because variable types do not need to be explicitly declared.

```python
x = 100
print(type(x))

x = "Python"
print(type(x))
```

Output:

```text
<class 'int'>
<class 'str'>
```

## 10. Constants

A constant is a named value intended to remain unchanged throughout program execution.

Python uses uppercase names to represent constants.

```python
PI = 3.14159
DAYS_IN_WEEK = 7
HOURS_IN_DAY = 24

print(PI)
print(DAYS_IN_WEEK)
print(HOURS_IN_DAY)
```

Python does not strictly enforce constants.

```python
PI = 3.14
PI = 5

print(PI)
```

Output:

```text
5
```

Reassigning constants is considered bad programming practice.

## 11. Variables vs Constants

| Variable | Constant |
|---|---|
| Value may change | Intended to remain fixed |
| Usually lowercase | Usually uppercase |
| salary = 25000 | PI = 3.14 |
| Reassignment is normal | Reassignment should be avoided |

## 12. Swapping Variables

### Using a temporary variable

```python
a = 10
b = 20

temp = a
a = b
b = temp

print(a, b)
```

Output:

```text
20 10
```

### Without a temporary variable

```python
a = 10
b = 20

a, b = b, a

print(a, b)
```

Output:

```text
20 10
```

## 13. Real-World Example - Banking System

```python
account_holder = "Anuradha"
balance = 10000
deposit = 5000

balance = balance + deposit

print("Account Holder:", account_holder)
print("Available Balance:", balance)
```

Output:

```text
Account Holder: Anuradha
Available Balance: 15000
```

## 14. Real-World Example - Shopping Bill

```python
product_name = "Laptop"
price = 40000
quantity = 2

GST_RATE = 0.18

subtotal = price * quantity
gst_amount = subtotal * GST_RATE
total_bill = subtotal + gst_amount

print("Product:", product_name)
print("Subtotal:", subtotal)
print("GST:", gst_amount)
print("Total Bill:", total_bill)
```

Output:

```text
Product: Laptop
Subtotal: 80000
GST: 14400.0
Total Bill: 94400.0
```

The GST rate is illustrative.

## 15. Real-World Example - Employee Salary

```python
employee_name = "Rahul"
basic_salary = 30000

BONUS_RATE = 0.10

bonus = basic_salary * BONUS_RATE
total_salary = basic_salary + bonus

print("Employee:", employee_name)
print("Total Salary:", total_salary)
```

Output:

```text
Employee: Rahul
Total Salary: 33000.0
```

## 16. AI/ML Model Configuration

```python
MODEL_NAME = "Crop Prediction Model"
MAX_EPOCHS = 100
LEARNING_RATE = 0.01

current_epoch = 1
accuracy = 0.85

print("Model:", MODEL_NAME)
print("Epoch:", current_epoch)
print("Accuracy:", accuracy)

current_epoch = 2
accuracy = 0.92

print("Updated Accuracy:", accuracy)
```

This example demonstrates model configuration and variable reassignment, not actual model training.

## 17. Chapter 02 Practice Questions with Solutions

### Q1. Calculate the sum of two numbers.

```python
a = 20
b = 30

print(a + b)
```

Output: 50

### Q2. Calculate the area of a circle.

```python
PI = 3.14
radius = 5

area = PI * radius * radius

print(area)
```

Output: 78.5

### Q3. Convert days into hours.

```python
HOURS_PER_DAY = 24
days = 5

print(days * HOURS_PER_DAY)
```

Output: 120

### Q4. Update product stock.

```python
stock = 100
sold_products = 25

stock = stock - sold_products

print(stock)
```

Output: 75

### Q5. Calculate annual salary.

```python
monthly_salary = 25000
MONTHS_IN_YEAR = 12

annual_salary = monthly_salary * MONTHS_IN_YEAR

print(annual_salary)
```

Output: 300000

## 18. Self-Practice Questions

1. Store personal and educational details in variables.
2. Assign three values in one line.
3. Assign the same value to three variables.
4. Update an employee salary.
5. Calculate the average of three marks.
6. Swap two numbers.
7. Convert hours into minutes.
8. Calculate a product discount.
9. Update a bank balance after deposit and withdrawal.
10. Calculate annual salary.
11. Generate a shopping bill.
12. Create an AI model configuration.

---

# Chapter 03 - Data Types

## 1. What is a Data Type?

A data type specifies the type of a value and determines the operations that can be performed on it.

```python
name = "Anuradha"
age = 22
salary = 25000.50
is_student = True
```

## 2. Built-in Python Data Types

| Category | Data Types |
|---|---|
| Numeric | int, float, complex |
| Text | str |
| Sequence | list, tuple, range |
| Mapping | dict |
| Set | set, frozenset |
| Boolean | bool |
| Binary | bytes, bytearray, memoryview |
| None | NoneType |

## 3. type() Function

The type() function returns the exact type of an object.

```python
a = 100
b = 25.5
c = "Python"

print(type(a))
print(type(b))
print(type(c))
```

Output:

```text
<class 'int'>
<class 'float'>
<class 'str'>
```

## 4. Integer - int

An integer is a whole number without a decimal point.

```python
a = 100
b = -50
c = 0

print(a, b, c)
print(type(a))
```

Output:

```text
100 -50 0
<class 'int'>
```

Real-world applications:

- Employee IDs
- Student roll numbers
- Product quantities
- Dataset record counts

## 5. Float - float

A float represents a floating-point number.

```python
salary = 25000.50
temperature = 36.5
percentage = 85.75

print(salary)
print(temperature)
print(percentage)
```

Output:

```text
25000.5
36.5
85.75
```

Real-world applications:

- Temperature
- Measurements
- Percentages
- Machine learning accuracy

## 6. Complex - complex

A complex number contains a real and imaginary part.

```python
number = 5 + 3j

print(number)
print(number.real)
print(number.imag)
print(type(number))
```

Output:

```text
(5+3j)
5.0
3.0
<class 'complex'>
```

Applications include scientific computing and signal processing.

## 7. String - str

A string is an immutable sequence of characters.

```python
name = "Anuradha"
city = 'Pune'
message = """Welcome to Python"""

print(name)
print(city)
print(message)
```

### String Indexing

Python indexing starts from zero.

```python
language = "PYTHON"

print(language[0])
print(language[2])
print(language[-1])
```

Output:

```text
P
T
N
```

| Character | P | Y | T | H | O | N |
|---|---|---|---|---|---|---|
| Positive Index | 0 | 1 | 2 | 3 | 4 | 5 |
| Negative Index | -6 | -5 | -4 | -3 | -2 | -1 |

Applications:

- Usernames
- Email addresses
- Text messages
- Chatbots
- Natural language processing

## 8. Boolean - bool

A Boolean represents either True or False.

```python
is_logged_in = True
is_payment_completed = False

print(is_logged_in)
print(is_payment_completed)
print(type(is_logged_in))
```

Output:

```text
True
False
<class 'bool'>
```

### Comparison Example

```python
a = 20
b = 10

print(a > b)
print(a == b)
```

Output:

```text
True
False
```

Applications:

- Login status
- Payment status
- Product availability
- Model training status

## 9. List - list

A list is an ordered and mutable collection that allows duplicate elements.

```python
subjects = ["Python", "SQL", "Linux"]

print(subjects)
print(subjects[0])
print(type(subjects))
```

Output:

```text
['Python', 'SQL', 'Linux']
Python
<class 'list'>
```

### Updating a List

```python
marks = [70, 80, 90]

marks[0] = 95

print(marks)
```

Output:

```text
[95, 80, 90]
```

### Mixed Data Types

```python
data = [10, "Python", 25.5, True]

print(data)
```

Properties:

- Ordered
- Mutable
- Allows duplicates
- Supports indexing
- Supports mixed data types

Applications:

- Shopping carts
- Student marks
- Feature collections
- Predictions

## 10. Tuple - tuple

A tuple is an ordered and immutable collection that allows duplicate elements.

```python
coordinates = (10, 20, 30)

print(coordinates)
print(coordinates[0])
print(type(coordinates))
```

Output:

```text
(10, 20, 30)
10
<class 'tuple'>
```

### Tuple Immutability

```python
numbers = (10, 20, 30)

# This raises TypeError:
# numbers[0] = 100
```

### Single-Element Tuple

```python
a = (10)
b = (10,)

print(type(a))
print(type(b))
```

Output:

```text
<class 'int'>
<class 'tuple'>
```

Applications:

- GPS coordinates
- Image dimensions
- RGB values
- Fixed configurations

## 11. Set - set

A set is an unordered and mutable collection of unique elements.

```python
numbers = {10, 20, 30, 10, 20}

print(numbers)
```

Possible output:

```text
{10, 20, 30}
```

### Adding Elements

```python
skills = {"Python", "SQL"}

skills.add("Linux")

print(skills)
```

Set output order is not guaranteed.

### Empty Set

```python
a = {}
b = set()

print(type(a))
print(type(b))
```

Output:

```text
<class 'dict'>
<class 'set'>
```

Applications:

- Removing duplicate records
- Finding unique customer IDs
- Identifying unique categories
- Data cleaning

## 12. Dictionary - dict

A dictionary stores information in key-value pairs.

Dictionary keys must be unique and hashable.

```python
student = {
    "name": "Anuradha",
    "age": 22,
    "course": "MCA",
    "city": "Pune"
}

print(student)
print(student["name"])
```

### Updating a Dictionary

```python
employee = {
    "name": "Rahul",
    "salary": 25000
}

employee["salary"] = 35000

print(employee)
```

Output:

```text
{'name': 'Rahul', 'salary': 35000}
```

Applications:

- User profiles
- Employee records
- API responses
- Model configurations
- JSON-like data

## 13. Range - range

A range represents an immutable sequence of integers.

Syntax:

```python
range(start, stop, step)
```

Example:

```python
numbers = range(1, 6)

print(list(numbers))
print(type(numbers))
```

Output:

```text
[1, 2, 3, 4, 5]
<class 'range'>
```

The stop value is excluded.

### Even Numbers

```python
print(list(range(2, 21, 2)))
```

Output:

```text
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
```

## 14. NoneType

None represents the absence of a value.

```python
result = None

print(result)
print(type(result))
```

Output:

```text
None
<class 'NoneType'>
```

### Real-World Example

```python
payment_id = None

payment_id = "PAY101"

print(payment_id)
```

None is different from zero and an empty string.

## 15. Frozenset

A frozenset is an immutable version of a set.

```python
numbers = frozenset([10, 20, 30, 10])

print(numbers)
print(type(numbers))
```

Possible output:

```text
frozenset({10, 20, 30})
<class 'frozenset'>
```

## 16. Binary Data Types

| Type | Description |
|---|---|
| bytes | Immutable sequence of bytes |
| bytearray | Mutable sequence of bytes |
| memoryview | Accesses buffer data without copying |

```python
a = b"Python"
b = bytearray(5)
c = memoryview(a)

print(type(a))
print(type(b))
print(type(c))
```

Output:

```text
<class 'bytes'>
<class 'bytearray'>
<class 'memoryview'>
```

Applications include image processing, file handling and network communication.

## 17. Mutable and Immutable Data Types

Mutable objects can be modified after creation.

```python
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
```

Output:

```text
[100, 20, 30]
```

Immutable objects cannot be modified after creation.

```python
name = "Python"

# This raises TypeError:
# name[0] = "J"
```

| Mutable | Immutable |
|---|---|
| list | int |
| dict | float |
| set | complex |
| bytearray | str |
| | tuple |
| | bool |
| | bytes |
| | range |
| | frozenset |
| | NoneType |

Immutable objects can still be referenced by reassigned variables.

```python
x = 10
x = 20

print(x)
```

## 18. List vs Tuple vs Set vs Dictionary

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Ordered | Yes | Yes | No | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Values only |
| Indexing | Yes | Yes | No | By key |
| Empty | [] | () | set() | {} |

Dictionaries preserve insertion order in Python 3.7 and later.

## 19. isinstance() Function

The isinstance() function checks whether an object belongs to a specified type or its subclass.

```python
x = 100

print(type(x))
print(isinstance(x, int))
```

Output:

```text
<class 'int'>
True
```

## 20. Real-World Example - E-commerce Product

```python
product_id = 101
product_name = "Laptop"
price = 45000.50
in_stock = True

available_colors = ["Black", "Silver"]
dimensions = (35, 25, 2)

product = {
    "id": product_id,
    "name": product_name,
    "price": price,
    "stock": in_stock
}

print(product)
print(available_colors)
print(dimensions)
```

## 21. Real-World Example - Data Cleaning

```python
customer_ids = [101, 102, 103, 101, 102]

unique_customers = set(customer_ids)

print(unique_customers)
```

Possible output:

```text
{101, 102, 103}
```

## 22. AI/ML Model Performance

```python
model_name = "Random Forest"
total_records = 1000
accuracy = 0.95
is_trained = True

features = ["temperature", "humidity", "rainfall"]

model_metrics = {
    "accuracy": 0.95,
    "precision": 0.93,
    "recall": 0.92
}

print("Model:", model_name)
print("Dataset Size:", total_records)
print("Accuracy:", accuracy)
print("Training Status:", is_trained)
print("Features:", features)
print("Metrics:", model_metrics)
```

These are sample model metrics, not measured training results.

## 23. Data Types in AI/ML

| Data Type | Application |
|---|---|
| int | Dataset record count |
| float | Accuracy and learning rate |
| str | Labels and text |
| bool | Training status |
| list | Features and predictions |
| tuple | Image dimensions |
| set | Unique categories |
| dict | Model configuration |
| None | Unavailable values |

## 24. Chapter 03 Practice Questions with Solutions

### Q1. Identify different data types.

```python
a = 100
b = 25.5
c = "Python"
d = True
e = 3 + 2j

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
```

### Q2. Update a list element.

```python
marks = [80, 70, 90, 85, 75]

marks[1] = 95

print(marks)
```

### Q3. Access first and last tuple elements.

```python
numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[-1])
```

### Q4. Remove duplicate values.

```python
numbers = [10, 20, 10, 30, 20, 40]

print(set(numbers))
```

### Q5. Update employee salary.

```python
employee = {"name": "Rahul", "salary": 25000}

employee["salary"] = 30000

print(employee)
```

### Q6. Compare two values.

```python
a = 50
b = 50

print(a == b)
```

### Q7. Generate numbers from 1 to 10.

```python
print(list(range(1, 11)))
```

### Q8. Count unique skills.

```python
skills = ["Python", "SQL", "Python", "Linux", "SQL"]

unique_skills = set(skills)

print(len(unique_skills))
```

Output: 3

## 25. Self-Practice Questions

1. Create five variables with different data types.
2. Check their types using type().
3. Create a list of programming languages.
4. Access the first and last characters of a string.
5. Create a tuple of city names.
6. Create a single-element tuple.
7. Create empty collections.
8. Update the third element of a list.
9. Remove duplicate student roll numbers.
10. Create a student dictionary.
11. Update a product price.
12. Generate even numbers using range().
13. Store student marks in a dictionary.
14. Create an AI model configuration.
15. Demonstrate mutable and immutable objects.

---

# Chapter 04 - Input and Output

## 1. What is Input?

Input is data provided by a user or an external source to a program for processing.

## 2. What is Output?

Output is the information or result produced by a program after processing the input.

## 3. Input-Process-Output Model

```text
Input -> Processing -> Output
10, 20 -> Addition -> 30
```

| Application | Input | Output |
|---|---|---|
| Calculator | Numbers | Result |
| ATM | Amount | Transaction status |
| Chatbot | User question | AI response |
| Login System | Credentials | Login status |
| Crop Prediction | Soil data | Recommended crop |

## 4. input() Function

The input() function is a built-in function used to accept user input during program execution.

Syntax:

```python
variable_name = input("Enter a value: ")
```

Example:

```python
name = input("Enter your name: ")

print(name)
```

Sample output:

```text
Enter your name: Anuradha
Anuradha
```

## 5. Default Data Type of input()

The input() function returns a string.

```python
age = input("Enter your age: ")

print(age)
print(type(age))
```

Sample output:

```text
Enter your age: 22
22
<class 'str'>
```

## 6. Common Input Mistake

```python
a = input("Enter first number: ")
b = input("Enter second number: ")

print(a + b)
```

For inputs 10 and 20:

```text
1020
```

This happens because both values are strings.

## 7. Integer Input

```python
age = int(input("Enter your age: "))

print(age)
print(type(age))
```

## 8. Float Input

```python
salary = float(input("Enter salary: "))

print(salary)
print(type(salary))
```

## 9. Addition Using User Input

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
```

Sample output:

```text
Enter first number: 10
Enter second number: 20
Addition: 30
```

## 10. print() Function

The print() function is used to display messages, values and results.

Complete syntax:

```python
print(*objects, sep=' ', end='\n', file=None, flush=False)
```

| Parameter | Purpose |
|---|---|
| objects | Values to display |
| sep | Separator between values |
| end | Ending of the output |
| file | Output destination |
| flush | Controls output flushing |

### Printing Text

```python
print("Hello World")
```

### Printing Variables

```python
name = "Anuradha"
age = 22

print(name)
print(age)
```

### Printing Multiple Values

```python
print("Python", "SQL", "Linux")
```

Output:

```text
Python SQL Linux
```

### Printing Expressions

```python
print(10 + 20)
print(10 * 5)
print(100 / 2)
```

Output:

```text
30
50
50.0
```

## 11. sep Parameter

The sep parameter specifies the separator between multiple printed values.

The default separator is a space.

```python
print("Python", "SQL", "Linux", sep="-")
```

Output:

```text
Python-SQL-Linux
```

### Date Formatting

```python
print(19, 12, 2026, sep="/")
```

Output:

```text
19/12/2026
```

## 12. end Parameter

The end parameter specifies what is printed after the last value.

The default ending is a newline.

```python
print("Hello", end=" ")
print("Python")
```

Output:

```text
Hello Python
```

### Custom Ending

```python
print("Loading", end="...")
print("Completed")
```

Output:

```text
Loading...Completed
```

## 13. sep vs end

| sep | end |
|---|---|
| Separates values | Controls output ending |
| Default is space | Default is newline |
| Between objects | After the last object |

## 14. Escape Sequences

Escape sequences begin with a backslash and represent special characters.

| Escape Sequence | Meaning |
|---|---|
| \n | Newline |
| \t | Horizontal tab |
| \\ | Backslash |
| \' | Single quote |
| \" | Double quote |
| \r | Carriage return |
| \b | Backspace |

### Newline Example

```python
print("Python\nSQL\nLinux")
```

Output:

```text
Python
SQL
Linux
```

### Tab Example

```python
print("Name\tAge\tCity")
print("Anu\t22\tPune")
```

### Quotes Example

```python
print("She said, \"Learn Python\"")
```

### Backslash Example

```python
print("C:\\Users\\Anuradha")
```

## 15. String Formatting

String formatting inserts variables or expressions into strings.

### Using Commas

```python
name = "Anuradha"
age = 22

print("My name is", name, "and my age is", age)
```

### String Concatenation

```python
name = "Anuradha"
city = "Pune"

print("My name is " + name + " and I live in " + city)
```

### format() Method

```python
name = "Anuradha"
age = 22

print("My name is {} and my age is {}".format(name, age))
```

### F-Strings

F-strings are formatted string literals introduced in Python 3.6.

```python
name = "Anuradha"
course = "MCA"

print(f"My name is {name} and I am pursuing {course}.")
```

### Expressions in F-Strings

```python
a = 10
b = 20

print(f"Addition: {a + b}")
print(f"Multiplication: {a * b}")
```

Output:

```text
Addition: 30
Multiplication: 200
```

### Decimal Formatting

```python
price = 125.56789

print(f"Price: {price:.2f}")
```

Output:

```text
Price: 125.57
```

### Percentage Formatting

```python
accuracy = 0.9532

print(f"Model Accuracy: {accuracy:.2%}")
```

Output:

```text
Model Accuracy: 95.32%
```

## 16. Multiple Inputs Using split()

The split() method divides a string into a list of smaller strings.

```python
first_name, last_name = input("Enter full name: ").split()

print("First Name:", first_name)
print("Last Name:", last_name)
```

This example expects exactly two words.

## 17. Multiple Numeric Inputs Using map()

```python
a, b = map(int, input("Enter two numbers: ").split())

print("Addition:", a + b)
```

Sample output:

```text
Enter two numbers: 10 20
Addition: 30
```

Processing:

```text
input() -> "10 20"
split() -> ["10", "20"]
map(int, ...) -> 10, 20
a, b -> a = 10, b = 20
```

## 18. input() vs print()

| input() | print() |
|---|---|
| Accepts input | Displays output |
| Returns a string | Returns None |
| Reads information | Writes information |

## 19. Real-World Example - Salary Calculator

```python
employee_name = input("Enter employee name: ")
salary = float(input("Enter monthly salary: "))

annual_salary = salary * 12

print("\n----- SALARY DETAILS -----")
print(f"Employee: {employee_name}")
print(f"Monthly Salary: Rs. {salary:.2f}")
print(f"Annual Salary: Rs. {annual_salary:.2f}")
```

## 20. Real-World Example - Shopping Billing System

```python
product = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

GST_RATE = 0.18

subtotal = price * quantity
gst = subtotal * GST_RATE
total = subtotal + gst

print("\n----- SHOPPING BILL -----")
print(f"Product: {product}")
print(f"Quantity: {quantity}")
print(f"Subtotal: Rs. {subtotal:.2f}")
print(f"GST: Rs. {gst:.2f}")
print(f"Total Bill: Rs. {total:.2f}")
```

The GST rate is illustrative.

## 21. AI/ML Model Performance Report

```python
model_name = input("Enter model name: ")
total_records = int(input("Enter dataset size: "))
accuracy = float(input("Enter accuracy (0 to 1): "))

print("\n----- MODEL REPORT -----")
print(f"Model: {model_name}")
print(f"Dataset Size: {total_records}")
print(f"Accuracy: {accuracy:.2%}")
```

Sample output:

```text
Model: Random Forest
Dataset Size: 1000
Accuracy: 95.00%
```

This example formats user-provided model information.

## 22. Chapter 04 Practice Questions with Solutions

### Q1. Display a welcome message.

```python
name = input("Enter your name: ")

print(f"Welcome, {name}!")
```

### Q2. Perform arithmetic calculations.

```python
a = int(input("Enter first number: "))
b = int(input("Enter nonzero second number: "))

print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division: {a / b}")
```

### Q3. Calculate the area of a rectangle.

```python
length = float(input("Enter length: "))
width = float(input("Enter width: "))

print(f"Area: {length * width:.2f}")
```

### Q4. Convert Celsius into Fahrenheit.

```python
celsius = float(input("Enter Celsius: "))

fahrenheit = (celsius * 9 / 5) + 32

print(f"Fahrenheit: {fahrenheit:.2f}")
```

### Q5. Display a formatted date.

```python
day = input("Enter day: ")
month = input("Enter month: ")
year = input("Enter year: ")

print(day, month, year, sep="-")
```

### Q6. Calculate average marks.

```python
a = float(input("Enter Python marks: "))
b = float(input("Enter SQL marks: "))
c = float(input("Enter Linux marks: "))

average = (a + b + c) / 3

print(f"Average: {average:.2f}")
```

### Q7. Multiply two numbers from one input line.

```python
a, b = map(int, input("Enter two numbers: ").split())

print(a * b)
```

### Q8. Calculate simple interest.

```python
principal = float(input("Enter principal: "))
rate = float(input("Enter annual interest rate: "))
time = float(input("Enter time in years: "))

interest = principal * rate * time / 100

print(f"Simple Interest: {interest:.2f}")
```

## 23. Self-Practice Questions

1. Create a personal profile using user input.
2. Calculate the sum of two numbers.
3. Calculate the average of three numbers.
4. Display programming languages using a pipe separator.
5. Print two messages on the same line.
6. Display personal details using escape sequences.
7. Calculate the area of a circle.
8. Convert kilometres into metres.
9. Calculate annual salary.
10. Calculate a product discount.
11. Calculate total marks and percentage.
12. Accept three integers in one line.
13. Create a restaurant billing system.
14. Update a bank balance.
15. Generate an AI model performance report.

## 24. Common Mistakes

| Incorrect | Correct |
|---|---|
| Print("Hello") | print("Hello") |
| input(Enter name) | input("Enter name") |
| print(Hello) | print("Hello") |
| Numeric calculations with input() strings | Use int() or float() |
| print("Name: {name}") | print(f"Name: {name}") |
| print("Hello", end=5) | print("Hello", end="5") |

---

# Mini Projects

## Project 01 - Student Result Management

Concepts: Variables, constants and basic calculations.

```python
student_name = "Anuradha"
roll_number = 101

python_marks = 85
sql_marks = 90
linux_marks = 80

TOTAL_SUBJECTS = 3
MAX_MARKS_PER_SUBJECT = 100

total_marks = python_marks + sql_marks + linux_marks
average = total_marks / TOTAL_SUBJECTS

maximum_marks = TOTAL_SUBJECTS * MAX_MARKS_PER_SUBJECT
percentage = total_marks / maximum_marks * 100

print("----- STUDENT RESULT -----")
print("Name:", student_name)
print("Roll Number:", roll_number)
print("Total Marks:", total_marks)
print("Average:", average)
print("Percentage:", percentage, "%")
```

Output:

```text
Name: Anuradha
Roll Number: 101
Total Marks: 255
Average: 85.0
Percentage: 85.0 %
```

## Project 02 - AI/ML Dataset Management

Concepts: Python data types and dataset information.

```python
dataset_name = "Student Performance Dataset"
total_records = 1000
training_percentage = 0.80
is_cleaned = True

features = [
    "study_hours",
    "attendance",
    "previous_marks"
]

dataset_shape = (1000, 3)
categories = {"Pass", "Fail"}

dataset_info = {
    "name": dataset_name,
    "records": total_records,
    "features": features,
    "shape": dataset_shape,
    "cleaned": is_cleaned
}

model_accuracy = None

training_records = int(total_records * training_percentage)
testing_records = total_records - training_records

print("----- DATASET INFORMATION -----")
print("Dataset:", dataset_name)
print("Records:", total_records)
print("Features:", features)
print("Shape:", dataset_shape)
print("Categories:", categories)
print("Cleaned:", is_cleaned)
print("Training Records:", training_records)
print("Testing Records:", testing_records)
print("Model Accuracy:", model_accuracy)
```

Expected record counts:

```text
Training Records: 800
Testing Records: 200
Model Accuracy: None
```

This is a simulation of dataset information, not actual dataset processing.

## Project 03 - Student Report Card Generator

Concepts: Input, output, variables, constants and f-strings.

```python
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course: ")

python_marks = float(input("Enter Python marks: "))
sql_marks = float(input("Enter SQL marks: "))
linux_marks = float(input("Enter Linux marks: "))
maths_marks = float(input("Enter Maths marks: "))
english_marks = float(input("Enter English marks: "))

TOTAL_SUBJECTS = 5
MAX_MARKS_PER_SUBJECT = 100

total = (
    python_marks + sql_marks + linux_marks
    + maths_marks + english_marks
)

average = total / TOTAL_SUBJECTS
maximum_marks = TOTAL_SUBJECTS * MAX_MARKS_PER_SUBJECT
percentage = total / maximum_marks * 100

print("\n" + "=" * 35)
print("       STUDENT REPORT CARD")
print("=" * 35)

print(f"Name       : {name}")
print(f"Roll No    : {roll_no}")
print(f"Course     : {course}")

print("-" * 35)

print(f"Python     : {python_marks:.2f}")
print(f"SQL        : {sql_marks:.2f}")
print(f"Linux      : {linux_marks:.2f}")
print(f"Maths      : {maths_marks:.2f}")
print(f"English    : {english_marks:.2f}")

print("-" * 35)

print(f"Total      : {total:.2f}/{maximum_marks}")
print(f"Average    : {average:.2f}")
print(f"Percentage : {percentage:.2f}%")

print("=" * 35)
```

The program assumes valid numeric marks between 0 and 100.

---

# Interview Questions and Answers

## Q1. What is Python?

Python is a high-level, interpreted, general-purpose programming language.

## Q2. Who developed Python?

Guido van Rossum.

## Q3. What is indentation?

Indentation is whitespace used to define code blocks in Python.

## Q4. What is a variable?

A variable is a named reference used to access a value.

## Q5. What is a constant?

A constant is a named value intended to remain unchanged.

## Q6. Does Python enforce constants?

No. Uppercase naming is used as a convention.

## Q7. Is Python case-sensitive?

Yes. The names age and Age are different.

## Q8. What is dynamic typing?

Dynamic typing means types belong to objects and variables can refer to objects of different types.

## Q9. What is a data type?

A data type specifies the type of a value and supported operations.

## Q10. What are Python numeric data types?

int, float and complex.

## Q11. How do you check a data type?

Using the type() function.

## Q12. What is the difference between a list and tuple?

Lists are mutable, whereas tuples are immutable.

## Q13. What is a set?

A set is an unordered collection of unique elements.

## Q14. What is a dictionary?

A dictionary stores information in key-value pairs.

## Q15. What is None?

None represents the absence of a value.

## Q16. What is mutability?

Mutability means an object can be modified after creation.

## Q17. Are strings mutable?

No. Strings are immutable.

## Q18. How do you create an empty set?

Using set().

## Q19. Can a list contain different data types?

Yes.

## Q20. What is the difference between type() and isinstance()?

type() returns the exact type. isinstance() checks whether an object belongs to a specified type or subclass.

## Q21. What is input()?

A built-in function used to accept user input.

## Q22. What does input() return?

A string.

## Q23. What is print()?

A built-in function used to display values.

## Q24. What does print() return?

None.

## Q25. What is the sep parameter?

It specifies the separator between printed values.

## Q26. What is the end parameter?

It specifies what is printed after the last value.

## Q27. What is an f-string?

A formatted string literal that supports embedded expressions.

## Q28. What is an escape sequence?

A special character combination beginning with a backslash.

## Q29. How do you accept an integer input?

```python
number = int(input("Enter number: "))
```

## Q30. How do you accept multiple integers?

```python
a, b = map(int, input().split())
```

## Q31. What happens when invalid text is passed to int()?

Python raises a ValueError.

## Q32. How do you display two decimal places?

```python
number = 25.5678

print(f"{number:.2f}")
```

Output: 25.57

## Q33. What is the difference between = and ==?

The assignment operator = assigns a value.
The comparison operator == compares two values.

---

# Day 03 Learning Progress

| Chapter | Topic | Status |
|---|---|---|
| 01 | Introduction to Python | Notes Prepared |
| 02 | Variables and Constants | Notes Prepared |
| 03 | Data Types | Notes Prepared |
| 04 | Input and Output | Notes Prepared |
| 05 | Type Casting | Upcoming |
| 06 | Operators | Upcoming |
| 07 | Conditional Statements | Upcoming |
| 08 | Loops | Upcoming |
| 09 | Break, Continue and Pass | Upcoming |

## Daily Task Tracker

- [x] Prepare Python chapter-wise notes
- [x] Study Variables and Constants
- [x] Study Data Types
- [x] Prepare Input and Output notes
- [ ] Execute practical examples
- [ ] Solve self-practice questions
- [ ] Implement mini projects
- [ ] HackerRank practice
- [ ] CodeChef practice
- [ ] LeetCode practice
- [ ] SQL practice
- [ ] Interview revision

## Learning Outcome

Today I focused on strengthening my theoretical foundation in Python through chapter-wise notes, definitions, examples, real-world applications and interview preparation.

The code examples and projects in this document are study references. Practical execution and independent problem solving are the next steps.

## Next Learning Target

Chapter 05 - Type Casting in Python.

---

**Anuradha Dwivedi**

**182 Days AI/ML Engineer Journey**

Learning. Practicing. Building. Improving.

