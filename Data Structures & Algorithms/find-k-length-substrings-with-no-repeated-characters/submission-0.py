from collections import defaultdict

class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        def validate(counts):
            for x in counts:
                if counts[x] <= 1:
                    continue
                else:
                    return False
            return True

        if len(s) < k:
            return 0

        l = 0
        r = k - 1
        counts = defaultdict(int)
        res = 0

        for x in s[l:r + 1]:
            counts[x] += 1
        if validate(counts):
            res += 1
        r += 1

        while (r < len(s)):
            counts[s[r]] += 1
            counts[s[l]] -= 1
            if validate(counts):
                res += 1

            r += 1
            l += 1
        return res



                


        