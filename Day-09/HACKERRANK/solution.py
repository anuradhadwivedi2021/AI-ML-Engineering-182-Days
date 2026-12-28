# HackerRank | sWAP cASE
# https://www.hackerrank.com/challenges/swap-case/problem
# Q. Swap uppercase and lowercase letters. Leave digits and spaces unchanged.
# Hint - The swapcase() method returns a new string with the case of each letter reversed.
# If the editor provides the input code, paste only the swap_case function.
#
# Sample input
# CodeXAni 09!
# Expected output
# cODExaNI 09!

def swap_case(s):
    return s.swapcase()


if __name__ == "__main__":
    print(swap_case(input()))
