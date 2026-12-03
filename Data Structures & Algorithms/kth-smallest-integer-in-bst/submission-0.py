# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = 0
        def dfs(node):
            nonlocal count
            if node is None:
                return

            result = dfs(node.left)
            if result is not None:
                return result
            
            count += 1
            if count == k:
                val = node.val
                return val

            result = dfs(node.right)
            if result is not None:
                return result

            return

        return dfs(root)
