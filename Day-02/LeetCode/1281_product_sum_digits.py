# LeetCode 1281 - Subtract the Product and Sum of Digits
# Difficulty: Easy
# Topic: Arithmetic Operators
# Time Complexity: O(d)
# Space Complexity: O(1)
# d represents the number of digits.

class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        total = 0

        while n > 0:
            digit = n % 10
            product *= digit
            total += digit
            n //= 10

        return product - total


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.subtractProductAndSum(234))

# Product: 2 * 3 * 4 = 24
# Sum: 2 + 3 + 4 = 9
# Expected Output: 15
