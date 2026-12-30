# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = []
        res = []

        queue.insert(0, root)

        while (len(queue) > 0):
            r = []
            for i in range(len(queue)):
                node = queue.pop()

                if node:
                    r.append(node.val)
                    queue.insert(0, node.left)
                    queue.insert(0, node.right)
            if r:
                res.append(r)
        return res


        