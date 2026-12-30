"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        d = {}
        dummy = head
        copy = Node(0)
        res = copy

        while(dummy):
            newNode = Node(dummy.val)
            copy.next = newNode
            copy = copy.next
            d[dummy] = copy
            dummy = dummy.next


        dummy = head
        while(dummy):
            if (dummy.random):
                x = d[dummy]
                x.random = d[dummy.random]
            dummy = dummy.next

        return res.next

        

        