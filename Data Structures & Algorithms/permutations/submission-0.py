class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(nums, picked, curr):
            if len(nums) == len(curr):
                res.append(curr.copy())
                return


            for i in range(len(nums)):
                if not picked[i]:
                    curr.append(nums[i])
                    picked[i] = True
                    backtrack(nums, picked, curr)

                    picked[i] = False
                    curr.pop()

        backtrack(nums, [False] * len(nums), [])
        return res