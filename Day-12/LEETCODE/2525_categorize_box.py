# Day 12 - LeetCode
# Question 2525: Categorize Box According to Criteria
# https://leetcode.com/problems/categorize-box-according-to-criteria/

class Solution:
    def categorizeBox(self, length, width, height, mass):
        volume = length * width * height

        bulky = max(length, width, height) >= 10000 or volume >= 10**9
        heavy = mass >= 100

        if bulky and heavy:
            return "Both"
        elif bulky:
            return "Bulky"
        elif heavy:
            return "Heavy"
        else:
            return "Neither"
