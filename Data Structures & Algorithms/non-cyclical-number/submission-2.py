class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumOfSquares(n)

        while slow != fast:
            slow = self.sumOfSquares(slow)
            fast = self.sumOfSquares(self.sumOfSquares(fast))

        if fast == 1:
            return True
        return False
        
    def sumOfSquares(self, n):
        s = 0
        while (n > 0):
            digit = n % 10
            s += digit * digit
            n = n // 10
        return s