# LeetCode 771 - Jewels and Stones
# Difficulty: Easy
# Topic: Strings, Sets, Membership
# Question: Count how many stones are jewels.
# Time Complexity: O(j + s) average
# Space Complexity: O(j)

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewel_set = set(jewels)
        count = 0

        for stone in stones:
            if stone in jewel_set:
                count += 1

        return count


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.numJewelsInStones("aA", "aAAbbbb"))

# Expected Output: 3
