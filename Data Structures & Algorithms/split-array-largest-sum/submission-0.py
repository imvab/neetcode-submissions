class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(m):
            subarrays = 1
            s = 0
            for n in nums:
                s += n
                if s > m:
                    subarrays += 1
                    if subarrays > k:
                        return False
                    s = n
            return True

        l = max(nums)
        r = sum(nums)

        res = r

        while l <= r:
            m = (l + r) // 2

            if canSplit(m):
                res = m
                r = m - 1
            else:
                l = m + 1
        return res
