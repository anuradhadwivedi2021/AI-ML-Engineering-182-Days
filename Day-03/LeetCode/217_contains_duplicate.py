# LeetCode 217 - Contains Duplicate
# Difficulty: Easy
# Topic: Lists, Sets
# Question: Return True if any value appears more than once.
# Time Complexity: O(n) average
# Space Complexity: O(n)

from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        unique_numbers = set(nums)

        return len(nums) != len(unique_numbers)


# Test Cases
if __name__ == "__main__":
    obj = Solution()
    print(obj.containsDuplicate([1, 2, 3, 1]))
    print(obj.containsDuplicate([1, 2, 3, 4]))

# Expected Output:
# True
# False
