# Question 05: Find the Runner-Up Score!
# Platform: HackerRank
# Difficulty: Easy
# Topic: Lists, Sets, Sorting
# Problem ID: find-second-maximum-number-in-a-list

n = int(input())

scores = list(map(int, input().split()))

# Remove duplicate scores
unique_scores = set(scores)

# Sort scores in descending order
sorted_scores = sorted(unique_scores, reverse=True)

# Display second highest score
print(sorted_scores[1])

# Sample Input:
# 5
# 2 3 6 6 5

# Expected Output:
# 5

# Time Complexity: O(n log n)
# Space Complexity: O(n)
