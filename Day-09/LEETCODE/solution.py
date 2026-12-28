# LeetCode | 125 - Valid Palindrome
# https://leetcode.com/problems/valid-palindrome/
# Q. Does the phrase read the same in both directions after removing punctuation and spaces? Keep digits and ignore case.
# Hint - Keep letters and digits with isalnum(), convert to lowercase and compare the sequence with its reverse.
# Paste the Solution class into the LeetCode editor.
# Expected output
# True
# False
# True

class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = []
        for char in s.lower():
            if char.isalnum():
                clean.append(char)
        return clean == clean[::-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.isPalindrome("Was it a rat I saw?"))
    print(solution.isPalindrome("Python 3"))
    print(solution.isPalindrome("!!!"))
