# CodeChef | First and Last Digit - FLOW004
# https://www.codechef.com/problems/FLOW004
# Q. For each number, add its first and last digits. The first input line gives the number of test cases.
# Hint - Read each number as a string. For a single digit, the first and last positions refer to the same digit.
# Submit the full script on CodeChef.
#
# Sample input
# 3
# 1234
# 7
# 908
# Expected output
# 5
# 14
# 17

def digit_sum(number):
    return int(number[0]) + int(number[-1])


if __name__ == "__main__":
    test_cases = int(input())
    for _ in range(test_cases):
        number = input().strip()
        print(digit_sum(number))
