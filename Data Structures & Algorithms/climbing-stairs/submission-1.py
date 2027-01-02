class Solution:
    def climbStairs(self, n: int) -> int:
        x = 1
        y = 2

        if n == 1:
            return x
        if n == 2:
            return y

        for i in range(2, n + 1):
            tmpX = y
            tmpY = x + y

            x = tmpX
            y = tmpY

        return x
        