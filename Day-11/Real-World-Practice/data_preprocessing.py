# Project: Basic Data Preprocessing
# Objective: Practice data cleaning using
# core Python before learning Pandas.

# Q1. Remove missing and duplicate values.

dataset = [
    10, 20, None, 30, 20,
    None, 40, 50, 10
]

cleaned_data = []

for value in dataset:
    if value is not None:
        if value not in cleaned_data:
            cleaned_data.append(value)

print("Original Dataset:", dataset)
print("Cleaned Dataset:", cleaned_data)
print("Original Size:", len(dataset))
print("Cleaned Size:", len(cleaned_data))


# Q2. Encode categorical data into numbers.
# This is a basic example of label encoding.

categories = [
    "Low", "High", "Medium",
    "Low", "High", "Medium"
]

mapping = {
    "Low": 0,
    "Medium": 1,
    "High": 2
}

encoded_data = []

for category in categories:
    encoded_data.append(mapping[category])

print("Original Categories:", categories)
print("Encoded Data:", encoded_data)
