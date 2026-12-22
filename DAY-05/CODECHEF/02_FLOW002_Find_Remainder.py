# CodeChef FLOW002 - Find Remainder
# Calculate the remainder for each test case.

t = int(input())

for i in range(t):
    a, b = map(int, input().split())
    print(a % b)
