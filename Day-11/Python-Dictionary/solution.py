# Definition:
# A dictionary is a mutable collection
# that stores data in key-value pairs.

# Q1. Create a student dictionary.

student = {
    "name": "Anuradha",
    "course": "MCA",
    "marks": 85
}

print(student)


# Q2. Update marks and add a new key.

student["marks"] = 90
student["specialization"] = "AI/ML"

print("Updated Dictionary:", student)


# Q3. Count the frequency of each character.

text = "python programming"
frequency = {}

for char in text:
    if char != " ":
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

print("Character Frequency:", frequency)


# Q4. Find the student with highest marks.

marks = {
    "Amit": 75,
    "Priya": 92,
    "Rahul": 80,
    "Sneha": 88
}

top_student = ""
highest = -1

for name, score in marks.items():
    if score > highest:
        highest = score
        top_student = name

print("Top Student:", top_student)
print("Highest Marks:", highest)
