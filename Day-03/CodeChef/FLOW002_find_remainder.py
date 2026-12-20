# Question 03: Find Remainder
# Platform: CodeChef
# Problem Code: FLOW002
# Difficulty: Beginner
# Topic: Modulus Operator

t = int(input())

for i in range(t):
    a, b = map(int, input().split())

    remainder = a % b

    print(remainder)

# Sample Input:
# 3
# 10 3
# 15 4
# 20 5

# Expected Output:
# 1
# 3
# 0
