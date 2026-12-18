# CodeChef | Add Two Numbers (FLOW001)
# The first line tells us how many pairs of numbers to read.
t = int(input())

for i in range(t):
    # split() separates the two values. map(int, ...) converts both to integers.
    a, b = map(int, input().split())
    print(a + b)
