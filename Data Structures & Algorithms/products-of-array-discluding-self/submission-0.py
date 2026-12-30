class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        pre = [0] * len(nums)
        pos = [0] * len(nums)

        pos[-1] = pre[0] = 1

        for i in range(1, len(nums)):
            pre[i] = pre[i - 1] * nums[i - 1]
    
        for i in range(len(nums) - 2, -1, -1):
            pos[i] = pos[i + 1] * nums[i + 1]

        for i in range(len(nums)):
            res[i] = pre[i] * pos[i]
        return res

