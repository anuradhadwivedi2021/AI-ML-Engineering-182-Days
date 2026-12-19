# LeetCode 2520 - Count the Digits That Divide a Number
# Difficulty: Easy
# Question: Count digits that divide the original number exactly.
# Constraint: The number contains no zero digits.
# Topic: Type Conversion, Modulus, Loops
# Time Complexity: O(d)
# Space Complexity: O(d)
# d represents the number of digits.

class Solution:
    def countDigits(self, num: int) -> int:
        count = 0

        for digit in str(num):
            digit = int(digit)

            if num % digit == 0:
                count += 1

        return count


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.countDigits(121))

# Expected Output: 2
