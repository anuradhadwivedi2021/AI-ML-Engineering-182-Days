# Day 13 - CodeChef
# Question: Lucky Four
# https://www.codechef.com/problems/LUCKFOUR
# Count the occurrences of digit 4.

t = int(input())

for i in range(t):
    number = input()
    count = 0

    for digit in number:
        if digit == "4":
            count += 1

    print(count)
