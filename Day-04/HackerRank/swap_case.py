# Day 04 | HackerRank Python
# Problem: sWAP cASE
# Difficulty: Easy

# https://www.hackerrank.com/challenges/swap-case/problem

# Question:
# Reverse the case of every letter.
# Keep numbers and symbols unchanged.

def swap_case(s):
    return s.swapcase()


if __name__ == "__main__":
    print(swap_case(input()))

# Input: PyThOn 2!
# Output: pYtHoN 2!
