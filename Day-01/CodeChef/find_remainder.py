"""CodeChef | Find Remainder (FLOW002)
The first line is the number of test cases.
Each following line contains two integers separated by a space.
"""

t = int(input())

for i in range(t):
    a, b = map(int, input().split())
    # For 17 and 5, the remainder is 2.
    print(a % b)
