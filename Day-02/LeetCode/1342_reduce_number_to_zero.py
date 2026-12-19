# LeetCode 1342 - Number of Steps to Reduce a Number to Zero
# Difficulty: Easy
# Topic: Arithmetic and Modulus Operators
# Time Complexity: O(log n) for positive n
# Space Complexity: O(1)

class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0

        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1

            steps += 1

        return steps


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.numberOfSteps(14))

# Expected Output: 6
