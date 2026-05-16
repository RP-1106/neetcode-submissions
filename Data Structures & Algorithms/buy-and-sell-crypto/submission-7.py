class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        pmax = 0
        l=0
        r=1

        while r<=len(prices)-1:
            if prices[l]<prices[r]:
                p = prices[r]-prices[l]
                pmax = max(p, pmax)
            else:
                l=r
            r+=1
        return pmax
