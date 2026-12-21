# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = root.val

        def dfs(root):
            if not root:
                return 0

            left, right = dfs(root.left), dfs(root.right)

            path = root.val
            path = max(path, path + left)
            path = max(path, path + right)

            self.maxSum = max(self.maxSum, path)

            if left < 0 and right < 0:
                return root.val
            else:
                return root.val + max(left, right)

        dfs(root)
        return self.maxSum