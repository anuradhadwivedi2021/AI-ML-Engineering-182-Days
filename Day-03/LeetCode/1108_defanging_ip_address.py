# LeetCode 1108 - Defanging an IP Address
# Difficulty: Easy
# Topic: Strings
# Question: Replace every period with [.] in an IP address.
# Time Complexity: O(n)
# Space Complexity: O(n), including output

class Solution:
    def defangIPaddr(self, address: str) -> str:
        result = address.replace(".", "[.]")
        return result


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.defangIPaddr("1.1.1.1"))

# Expected Output: 1[.]1[.]1[.]1
