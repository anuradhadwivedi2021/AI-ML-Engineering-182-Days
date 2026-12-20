# LeetCode 1929 - Concatenation of Array
# Difficulty: Easy
# Topic: Lists
# Question: Concatenate an array with itself.
# Time Complexity: O(n)
# Space Complexity: O(n), including output

from typing import List

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        result = nums + nums
        return result


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.getConcatenation([1, 2, 1]))

# Expected Output: [1, 2, 1, 1, 2, 1]
