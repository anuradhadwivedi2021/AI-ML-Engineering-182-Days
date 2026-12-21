# Day 04 - Python Fundamentals

## Chapter 01 - Introduction to Python

Python is a high-level, general-purpose programming
language known for its readable syntax.

### Applications

- Artificial Intelligence
- Machine Learning
- Data Analytics
- Web Development
- Automation
- Software Development

### Setup

Check Python installation using python --version.

Select the Python interpreter in VS Code.

Run Python programs using python filename.py.


## Chapter 02 - Variables and Constants

A variable is a name that refers to a value.

Examples:

    name = "Anuradha"
    age = 21
    city = "Pune"

### Variable Naming Rules

- Cannot start with a number.
- Cannot contain spaces.
- Cannot use reserved keywords.
- Variable names are case-sensitive.

### Constants

Constants represent values intended to remain unchanged.

    PI = 3.14159
    MAX_MARKS = 100

Uppercase naming is a convention.
Python does not enforce constant values.


## Chapter 03 - Data Types

Data types describe the kind of value an object holds.

| Data Type | Example |
|---|---|
| int | 100 |
| float | 98.5 |
| str | "Python" |
| bool | True |
| list | [1, 2, 3] |
| tuple | (1, 2, 3) |
| set | {1, 2, 3} |
| dict | {"name": "Asha"} |
| NoneType | None |

The type() function returns the type of an object.

### Mutable Data Types

- List
- Dictionary
- Set

### Immutable Data Types

- Integer
- Float
- String
- Tuple
- Boolean


## Chapter 04 - Input and Output

The input() function accepts user input as a string.

The print() function displays output.

Example:

    name = input("Enter name: ")
    print(name)

### Formatted Strings

    name = "Anuradha"
    print(f"Hello {name}")


## Chapter 05 - Type Casting

Type casting converts a value from one type to another.

### Implicit Conversion

Python automatically converts compatible numeric
types when required.

### Explicit Conversion

The programmer converts a value using a function.

    int("100")
    float(100)
    str(2026)
    bool(1)

### Important Examples

- int("250") returns 250
- float("95.5") returns 95.5
- int(98.75) returns 98
- int(-4.9) returns -4
- str(100) returns "100"
- bool(0) returns False
- bool("False") returns True

### Common Mistakes

- input() returns a string.
- int("12.5") raises ValueError.
- int() removes the fractional part of a float.
- Numeric conversion removes leading zeros.
- Empty strings are false in a Boolean context.

## Additional Platform Practice

- split() separates a string.
- join() combines strings using a separator.
- lower() converts letters to lowercase.
- swapcase() reverses letter case.
- map() applies a function to each input item.
