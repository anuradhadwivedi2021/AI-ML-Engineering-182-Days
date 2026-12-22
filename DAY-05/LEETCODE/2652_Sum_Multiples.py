# LeetCode 2652 - Sum Multiples
# Find the sum of numbers divisible by 3, 5 or 7.

class Solution:
    def sumOfMultiples(self, n):
        total = 0

        for i in range(1, n + 1):
            if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
                total += i

        return total
