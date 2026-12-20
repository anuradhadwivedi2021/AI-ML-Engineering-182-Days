# LeetCode 2011 - Final Value of Variable
# Difficulty: Easy
# Topic: Variables, Strings
# Question: Calculate the final value of X after operations.
# Time Complexity: O(n)
# Space Complexity: O(1)

from typing import List

class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        x = 0

        for operation in operations:
            if "+" in operation:
                x += 1
            else:
                x -= 1

        return x


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.finalValueAfterOperations(["--X", "X++", "X++"]))

# Expected Output: 1
