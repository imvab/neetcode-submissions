class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = set()

        for i in range(len(nums) - 3):
            one = nums[i]
            for j in range(i + 1, len(nums) - 2):
                two = nums[j]

                k = j + 1
                l = len(nums) - 1

                while (k < l):
                    sm = one + two + nums[k] + nums[l]

                    if sm == target:
                        res.add((one, two, nums[k], nums[l]))
                        k += 1
                        l -= 1
                    elif sm < target:
                        k += 1
                    else:
                        l -= 1

        res = [list(s) for s in res]
        return res
