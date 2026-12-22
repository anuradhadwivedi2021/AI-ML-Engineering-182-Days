# LeetCode 2535 - Difference Between Element Sum and Digit Sum
# Find the absolute difference between element sum and digit sum.

class Solution:
    def differenceOfSum(self, nums):
        element_sum = sum(nums)
        digit_sum = 0

        for number in nums:
            while number > 0:
                digit_sum += number % 10
                number //= 10

        return abs(element_sum - digit_sum)
