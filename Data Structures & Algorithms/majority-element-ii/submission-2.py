class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)

        for n in nums:
            count[n] += 1

            if len(count) <= 2:
                continue

            new_count = defaultdict(int)
            for key in count.keys():
                count[key] -= 1
                if count[key] >= 1:
                    new_count[key] = count[key]

            count = new_count

        nby3 = len(nums) // 3
        res = []
        for key in count:
            count = 0
            for n in nums:
                if n == key:
                    count += 1
            if count > nby3:
                res.append(key)

        return res

