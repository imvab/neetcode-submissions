class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x // 2
        val = l

        if x <= 1:
            return x

        while l <= r:
            m = (l + r) // 2
            res = m * m

            if res > x:
                r = m - 1
            elif res < x:
                val = m
                l = m + 1
            else:
                return m
        return val
        