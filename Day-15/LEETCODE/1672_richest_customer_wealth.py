# Day 15 - LeetCode
# Question 1672: Richest Customer Wealth
# https://leetcode.com/problems/richest-customer-wealth/

class Solution:
    def maximumWealth(self, accounts):
        richest = 0

        for customer in accounts:
            total = sum(customer)

            if total > richest:
                richest = total

        return richest
