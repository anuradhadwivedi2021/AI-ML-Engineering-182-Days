# Day 14 - CodeChef
# Question: Reverse The Number
# https://www.codechef.com/problems/FLOW007
# Reverse a number using slicing.

t = int(input())

for i in range(t):
    number = input()
    reverse = number[::-1]

    print(int(reverse))
