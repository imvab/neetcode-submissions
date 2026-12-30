# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, node, mn, mx):
        if (not node):
            return True
        if (node.val <= mn or node.val >= mx):
            return False
        return self.dfs(node.left, mn, node.val) and self.dfs(node.right, node.val, mx)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.dfs(root, -99999, 99999)
        