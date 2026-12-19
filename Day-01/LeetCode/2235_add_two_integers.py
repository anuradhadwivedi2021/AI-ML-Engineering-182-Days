# LeetCode 2235 - Add Two Integers
# Difficulty: Easy
# Question: Return the sum of two integers.
# Topic: Variables, Addition, Functions
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def sum(self, num1: int, num2: int) -> int:
        result = num1 + num2
        return result


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.sum(12, 5))

# Expected Output: 17
