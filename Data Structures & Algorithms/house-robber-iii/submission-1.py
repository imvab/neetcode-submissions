# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, node: Optional[TreeNode]) -> int:
        dp = {}

        def dfs(root, take):
            if not root:
                return 0
            
            if (root, take) in dp:
                return dp[(root, take)]

            if not take:
                res = max(dfs(root.right, False) + dfs(root.left, True), dfs(root.right, False) + dfs(root.left, False), dfs(root.right, True) + dfs(root.left, True), dfs(root.right, True) + dfs(root.left, False))
                dp[(root, take)] = res
                return res

            res = dfs(root.right, False) + dfs(root.left, False) + root.val
            dp[(root, take)] = res
            return res
        
        return max(dfs(node, True), dfs(node, False))
            