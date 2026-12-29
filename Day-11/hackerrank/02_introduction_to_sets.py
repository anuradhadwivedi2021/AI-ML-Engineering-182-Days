# Platform: HackerRank
# Problem: Introduction to Sets
# https://www.hackerrank.com/challenges/py-introduction-to-sets/problem

# Question:
# Calculate the average of distinct values.

def average(array):
    unique_values = set(array)
    return sum(unique_values) / len(unique_values)


if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(average(arr))
