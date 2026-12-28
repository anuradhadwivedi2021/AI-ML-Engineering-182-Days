# HackerRank | Find the Runner-Up Score!
# https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
# Q. Find the second-highest distinct score. The first line gives the number of scores and the next line contains the scores.
# Hint - Use set() to remove duplicates and sorted() to put the scores in order. Index -2 selects the second-highest score. The input needs two distinct scores.
# Use the full script or keep the existing input code in the editor and call runner_up once.
#
# Sample input
# 6
# 4 9 9 2 7 7
# Expected output
# 7

def runner_up(scores):
    unique_scores = sorted(set(scores))
    return unique_scores[-2]


if __name__ == "__main__":
    n = int(input())
    scores = list(map(int, input().split()))
    print(runner_up(scores))
