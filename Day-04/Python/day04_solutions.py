# ==================================================
# DAY 04 - PYTHON FUNDAMENTALS
# Author: Anuradha Dwivedi
# Topics: Variables, Data Types, Input, Output, Casting
# ==================================================

# Q1. Store and display personal information.

name = "Asha"
age = 21
city = "Pune"
course = "MCA"

print(name, age, city, course)


# Q2. Display different Python data types.

print(type("Python"))
print(type(100))
print(type(95.5))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))
print(type({1, 2, 3}))
print(type({"name": "Asha"}))


# Q3. Take name and age from the user.

name = input("Name: ")
age = int(input("Age: "))

print(f"{name} is {age} years old.")


# Q4. Convert string into integer.

number = int("250")

print(number, type(number))


# Q5. Convert integer into float.

price = float(100)

print(price, type(price))


# Q6. Convert float into integer.

marks_int = int(98.75)

print(marks_int)

# Expected output: 98


# Q7. Convert integer into string.

year = str(2026)

print(year, type(year))


# Q8. Accept marks as a float.

marks = float(input("Marks: "))

print(marks, type(marks))


# Q9. Create a student profile using f-string.

course = input("Course: ")
city = input("City: ")

print(f"{name} | Age {age} | {course} | {city} | Marks {marks:.2f}")


# Q10. Display data type before and after casting.

raw = input("Whole number: ")

print("Before:", raw, type(raw))

value = int(raw)

print("After:", value, type(value))


# END OF DAY 04 PRACTICE
