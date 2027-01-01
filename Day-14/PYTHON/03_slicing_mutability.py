# Slicing and Mutable vs Immutable

# Q1. Print first three characters.
text = "Python"
print(text[:3])

# Q2. Reverse a string.
print(text[::-1])

# Q3. Slice a list.
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])

# Q4. Reverse a list.
print(numbers[::-1])

# Q5. Demonstrate mutable list.
numbers[0] = 100
print(numbers)

# Q6. Demonstrate immutable string.
name = "Anu"
new_name = "S" + name[1:]
print(name)
print(new_name)

# Q7. Demonstrate mutable dictionary.
student = {"name": "Anu", "marks": 80}
student["marks"] = 90
print(student)

# Q8. Demonstrate immutable tuple.
values = (10, 20, 30)
new_values = values + (40,)
print(values)
print(new_values)
