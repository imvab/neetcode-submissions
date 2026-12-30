class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        if (len(nums) < 3):
            return res
        for i in range(0, len(nums) - 2):
            if (i > 0 and nums[i] == nums[i - 1]):
                continue
            target = -nums[i]
            start = i + 1
            end = len(nums) - 1

            while (start < end):
                sums = nums[start] + nums[end]
                if (target == sums):
                    res.append([nums[i], nums[start], nums[end]])
                    
                    while (start < end and nums[start] == nums[start + 1]):
                        start += 1
                    while (start < end and nums[end] == nums[end - 1]):
                        end -= 1
                    start += 1
                    end -= 1

                elif (target > sums):
                    start += 1
                else:
                    end -= 1

        return res

        