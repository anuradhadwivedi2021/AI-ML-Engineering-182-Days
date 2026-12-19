# LeetCode 2413 - Smallest Even Multiple
# Difficulty: Easy
# Question: Find the smallest positive multiple of both 2 and n.
# Topic: Modulus, Conditional Statements
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return n * 2


# Test Cases
if __name__ == "__main__":
    obj = Solution()
    print(obj.smallestEvenMultiple(5))
    print(obj.smallestEvenMultiple(6))

# Expected Output:
# 10
# 6
