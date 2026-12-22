# CodeChef FLOW001 - Add Two Numbers
# Calculate the sum of two integers for each test case.

t = int(input())

for i in range(t):
    a, b = map(int, input().split())
    print(a + b)
