# Definition:
# A tuple is an ordered and immutable
# collection that allows duplicate values.

# Q1. Count the occurrence of an element.

numbers = (10, 20, 30, 20, 40, 20)

print("Occurrences:", numbers.count(20))


# Q2. Find the sum of tuple elements.

total = 0

for num in numbers:
    total += num

print("Tuple Sum:", total)


# Q3. Convert a tuple into a list,
# add an element and convert it back.

values = (10, 20, 30)

temp = list(values)
temp.append(40)

values = tuple(temp)

print("Updated Tuple:", values)
