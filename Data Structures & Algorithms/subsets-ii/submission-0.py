class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()

        def backtrack(i, curr):
            if (i == len(nums)):
                res.add(tuple(curr))
                return

            # take
            backtrack(i + 1, curr)
            curr.append(nums[i])
            backtrack(i + 1, curr)
            curr.pop()

        backtrack(0, [])
        return [list(e) for e in res]