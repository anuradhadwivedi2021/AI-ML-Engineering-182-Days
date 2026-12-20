# Question 01: Add Two Numbers
# Platform: CodeChef
# Problem Code: FLOW001
# Difficulty: Beginner
# Topic: Input, Addition, Loops

# Number of test cases
t = int(input())

for i in range(t):
    a, b = map(int, input().split())

    result = a + b

    print(result)

# Sample Input:
# 3
# 1 2
# 100 200
# 10 20

# Expected Output:
# 3
# 300
# 30
