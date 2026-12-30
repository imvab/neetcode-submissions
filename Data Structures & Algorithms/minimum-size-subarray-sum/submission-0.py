class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        s = 0
        m = 99999
        for R in range(len(nums)):
            s += nums[R]
            while s >= target:
                m = min(m, R - L + 1)
                s -= nums[L]
                L += 1
        return m if m < 99999 else 0
