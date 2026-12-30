# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1 = []
        s2 = []

        d1 = l1
        d2 = l2
        while d1:
            s1.insert(0, d1.val)
            d1 = d1.next
        while d2:
            s2.insert(0, d2.val)
            d2 = d2.next
        
        carry = 0
        res = ListNode()
        dres = res
        while s1 and s2:
            v1 = s1.pop()
            v2 = s2.pop()
            nn = ListNode((v1 + v2 + carry) % 10)
            dres.next = nn
            dres = dres.next
            carry = (v1 + v2 + carry) // 10
        
        while s1:
            v1 = s1.pop()
            nn = ListNode((v1 + carry) % 10)
            dres.next = nn
            dres = dres.next
            carry = (v1 + carry) // 10
        while s2:
            v2 = s2.pop()
            nn = ListNode((v2 + carry) % 10)
            dres.next = nn
            dres = dres.next
            carry = (v2 + carry) // 10
        if (carry != 0):
            nn = ListNode(1)
            dres.next = nn
            dres = dres.next

        # prev = None
        # curr = res.next
        # while (curr):
        #     nxt = curr.next
        #     curr.next = prev
        #     prev = curr
        #     curr = nxt

        return res.next


