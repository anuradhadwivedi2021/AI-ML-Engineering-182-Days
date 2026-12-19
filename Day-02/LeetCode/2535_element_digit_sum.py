# LeetCode 2535 - Difference Between Element Sum and Digit Sum
# Difficulty: Easy
# Topic: Arithmetic Operators and Lists
# Time Complexity: O(n * d)
# Space Complexity: O(1)
# d represents the maximum number of digits.

from typing import List

class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        element_sum = sum(nums)
        digit_sum = 0

        for num in nums:
            while num > 0:
                digit_sum += num % 10
                num //= 10

        return abs(element_sum - digit_sum)


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.differenceOfSum([1, 15, 6, 3]))

# Element Sum: 25
# Digit Sum: 16
# Expected Output: 9
