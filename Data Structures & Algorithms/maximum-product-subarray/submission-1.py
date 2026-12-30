class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = nums[0]
        mn = nums[0]
        msf = nums[0]

        for i in range(1, len(nums)):
            x = max(nums[i], nums[i] * mx, nums[i] * mn)
            y = min(nums[i], nums[i] * mx, nums[i] * mn)

            mx = x
            mn = y
            msf = max(msf, mx)

        return msf
        