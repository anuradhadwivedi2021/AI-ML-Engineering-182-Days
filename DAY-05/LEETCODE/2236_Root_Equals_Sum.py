# LeetCode 2236 - Root Equals Sum of Children
# Check whether the root value equals the sum of its children.

class Solution:
    def checkTree(self, root):
        return root.val == root.left.val + root.right.val
