# LeetCode 2652 - Sum Multiples
# Difficulty: Easy
# Topic: Modulus and Logical OR
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def sumOfMultiples(self, n: int) -> int:
        total = 0

        for i in range(1, n + 1):
            if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
                total += i

        return total


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.sumOfMultiples(7))

# Multiples: 3, 5, 6, 7
# Expected Output: 21
