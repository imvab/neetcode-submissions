# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head or not head.next:
            return None

        dummy = ListNode(-1, head)
        nth = head

        for i in range(n):
            head = head.next

        prev = dummy
        while (head):
            prev = nth
            head = head.next
            nth = nth.next

        prev.next = nth.next
        return dummy.next
        

        

       
        