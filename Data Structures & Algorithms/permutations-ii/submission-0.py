class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()

        def dfs(i, picked, curr):
            if len(nums) == len(curr):
                res.add(tuple(curr))
                return

            for i in range(len(nums)):
                if not picked[i]:
                    picked[i] = True
                    curr.append(nums[i])
                    dfs(i + 1, picked, curr)
                    picked[i] = False
                    curr.pop()
        dfs(0, [False] * len(nums), [])
        return [list(r) for r in res]