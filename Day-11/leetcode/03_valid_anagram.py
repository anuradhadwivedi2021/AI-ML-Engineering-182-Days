# Platform: LeetCode
# Problem 242: Valid Anagram
# Difficulty: Easy
# https://leetcode.com/problems/valid-anagram/

# Question:
# Check whether two strings contain
# the same characters with equal frequencies.

class Solution:
    def isAnagram(self, s, t):

        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}

        for char in s:
            count_s[char] = count_s.get(char, 0) + 1

        for char in t:
            count_t[char] = count_t.get(char, 0) + 1

        return count_s == count_t


print(Solution().isAnagram("anagram", "nagaram"))
