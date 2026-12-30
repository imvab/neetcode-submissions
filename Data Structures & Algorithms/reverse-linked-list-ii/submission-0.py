# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], l: int, r: int) -> Optional[ListNode]:
        def reverse(node):
            prev = None
            curr = node
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        d = ListNode()
        d.next = head
        prev = None
        dummy = head
        for _ in range(l - 1):
            prev = dummy
            dummy = dummy.next
        if prev:
            prev.next = None

        print(dummy.val)
        r -= l
        temp = dummy
        nxt = temp.next
        for _ in range(r):
            temp = temp.next
            nxt = temp.next
        if temp:
            temp.next = None
        print(temp.val)
        
        rev = reverse(dummy)

        if prev:
            prev.next = rev
        else:
            d.next = rev
        while rev.next:
            rev = rev.next
        rev.next = nxt
        return d.next



