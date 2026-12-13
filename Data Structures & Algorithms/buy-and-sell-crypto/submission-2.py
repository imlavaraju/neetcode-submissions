class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprice = 0
        for i in range(len(prices)):
            for j in range(i,len(prices)):
                maxprice = max(maxprice,(prices[j]-prices[i]))
        return maxprice
