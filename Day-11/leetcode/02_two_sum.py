# Platform: LeetCode
# Problem 1: Two Sum
# Difficulty: Easy
# https://leetcode.com/problems/two-sum/

# Question:
# Return indices of two numbers
# whose sum equals the target.

class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i in range(len(nums)):
            required = target - nums[i]

            if required in seen:
                return [seen[required], i]

            seen[nums[i]] = i


print(Solution().twoSum([2, 7, 11, 15], 9))
