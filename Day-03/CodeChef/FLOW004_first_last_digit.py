# Question 04: First and Last Digit
# Platform: CodeChef
# Problem Code: FLOW004
# Difficulty: Beginner
# Topic: Strings, Indexing, Type Conversion

t = int(input())

for i in range(t):
    number = input().strip()

    # Extract first digit
    first_digit = int(number[0])

    # Extract last digit
    last_digit = int(number[-1])

    result = first_digit + last_digit

    print(result)

# Sample Input:
# 3
# 1234
# 5678
# 999

# Expected Output:
# 5
# 13
# 18
