# Day 14 - LeetCode
# Question 1431: Kids With the Greatest Number of Candies
# https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/

class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        highest = max(candies)

        result = [
            i + extraCandies >= highest
            for i in candies
        ]

        return result
