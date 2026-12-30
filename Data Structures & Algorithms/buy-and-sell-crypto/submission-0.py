class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = 999999
        maxProfit = 0

        for price in prices:
            if (price < minPrice):
                minPrice = price
            else:
                maxProfit = max(maxProfit, price - minPrice)
        return maxProfit
        