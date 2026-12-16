class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit=-math.inf
        minPrice=math.inf
        for price in prices:
            minPrice=min(minPrice,price)
            maxProfit=max(maxProfit,price-minPrice)
        return maxProfit

        