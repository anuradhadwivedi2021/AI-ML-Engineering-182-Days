# Day 04 | HackerRank Python
# Problem: String Split and Join
# Difficulty: Easy

# https://www.hackerrank.com/challenges/python-string-split-and-join/problem

# Question:
# Replace spaces in a string with hyphens.

def split_and_join(line):
    return "-".join(line.split(" "))


if __name__ == "__main__":
    print(split_and_join(input()))

# Input: I love Python
# Output: I-love-Python
