# Platform: LeetCode
# Problem 217: Contains Duplicate
# Difficulty: Easy
# https://leetcode.com/problems/contains-duplicate/

# Question:
# Return True if any value appears at least twice.

class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False


print(Solution().containsDuplicate([1, 2, 3, 1]))
