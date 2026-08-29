class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf, minPrice = 0, 1000

        for price in prices :
            maxProf = max(maxProf , (price - minPrice))
            minPrice = min(minPrice , price)

        return maxProf