class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while (start < end):
            mid = (start + end) // 2

            if (nums[mid] > nums[end]):
                start = mid + 1
            else:
                end = mid

        rotated_index = start
        l = 0
        r = len(nums) - 1
        if (target >= nums[rotated_index] and target <= nums[r]):
            l = rotated_index
            r = len(nums) - 1
        else:
            l = 0
            r = rotated_index - 1
        
        while (l <= r):
            mid = (l + r) // 2
            if (nums[mid] > target):
                r = mid - 1
            elif (nums[mid] < target):
                l = mid + 1
            else:
                return mid
        return -1