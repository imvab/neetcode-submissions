class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        q = []
        for num in nums:
            heapq.heappush(q, -num)

        res = None
        for i in range(k):
            res = heapq.heappop(q)
        return -res