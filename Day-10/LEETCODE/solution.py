# LeetCode | 283 - Move Zeroes
# https://leetcode.com/problems/move-zeroes/
# Q. Move all zeros to the end of the list in place. Preserve the relative order of the other numbers.
# Hint - The write index marks the next position for a nonzero number. Swap each nonzero value into that position.
# Paste the import and the Solution class into LeetCode. The method updates the list in place.
# Expected output
# [4, 7, -2, 0, 0]

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1


if __name__ == "__main__":
    numbers = [0, 4, 0, 7, -2]
    Solution().moveZeroes(numbers)
    print(numbers)
