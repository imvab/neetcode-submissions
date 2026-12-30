# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        merged  = ListNode()
        head = ListNode(None, merged)
        
        
        while(l1 != None and l2 != None):
            if (l1.val <= l2.val):
                merged.next = ListNode(l1.val, None)
                merged = merged.next
                l1 = l1.next
            else:
                merged.next = ListNode(l2.val, None)
                merged = merged.next
                l2 = l2.next
                
        if (l1 != None):
            while(l1 != None):
                merged.next = ListNode(l1.val, None)
                merged = merged.next
                l1 = l1.next
        if (l2 != None):
            while(l2 != None):
                merged.next = ListNode(l2.val, None)
                merged = merged.next
                l2 = l2.next
                
        return head.next.next