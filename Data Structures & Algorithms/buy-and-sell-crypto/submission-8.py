class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        maxprofit=0
        minprice=float('inf')

        for r in range(len(prices)):
            if prices[r]<minprice:
                minprice = prices[r]
            profit = max(profit, prices[r]-minprice)
            maxprofit = max(maxprofit, profit)
        return maxprofit

    
