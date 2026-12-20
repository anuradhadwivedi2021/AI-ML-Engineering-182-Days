# Question 05: Sum of Digits
# Platform: CodeChef
# Problem Code: FLOW006
# Difficulty: Beginner
# Topic: Strings, Type Conversion, Loops

t = int(input())

for i in range(t):
    number = input().strip()

    total = 0

    for digit in number:
        total += int(digit)

    print(total)

# Sample Input:
# 3
# 123
# 456
# 999

# Expected Output:
# 6
# 15
# 27
