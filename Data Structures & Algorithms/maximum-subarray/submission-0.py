class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_max = 0
        max_so_far = -9999

        for num in nums:
            curr_max = max(num, num + curr_max)
            max_so_far = max(max_so_far, curr_max)

        return max_so_far
        