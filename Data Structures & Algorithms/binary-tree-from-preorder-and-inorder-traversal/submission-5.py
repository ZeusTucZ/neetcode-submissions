# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_of = {val: i for i, val in enumerate(inorder)}
        self.pre_idx = 0          # next root in preorder

        def Tree(left, right):
            if left > right:               # empty range?
                return None

            root_val = preorder[self.pre_idx]
            self.pre_idx += 1                   # advance the pointer
            root = TreeNode(root_val)

            mid = index_of[root_val]
            root.left  = Tree(left, mid - 1)
            root.right = Tree(mid + 1, right)
            return root

        return Tree(0, len(preorder) - 1)