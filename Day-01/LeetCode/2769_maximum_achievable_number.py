# LeetCode 2769 - Find the Maximum Achievable Number
# Difficulty: Easy
# Question: Find the maximum achievable number using t operations.
# Topic: Mathematical Operations
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        result = num + 2 * t
        return result


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.theMaximumAchievableX(4, 1))

# Expected Output: 6
