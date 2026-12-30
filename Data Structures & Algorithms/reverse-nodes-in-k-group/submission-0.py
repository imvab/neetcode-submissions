# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getKthNode(self, curr, k):
        while (curr and k > 1):
            curr = curr.next
            k -= 1
        return curr

    def reverse(self, curr):
        prev = None
        while (curr):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp = head
        prev = ListNode()
        head = prev
        while True:
            last = self.getKthNode(temp, k)

            if not last:
                prev.next = temp
                break
            
            nxt = last.next
            last.next = None

            first = temp

            prev.next = self.reverse(first)
            prev = first
            temp = nxt
        return head.next






        