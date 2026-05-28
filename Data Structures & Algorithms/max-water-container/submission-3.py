class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l=0
        r=len(heights)-1

        max_amt = 0
        while l<r:
            h = min(heights[l], heights[r])
            w = abs(l-r)
            max_amt = max(max_amt, h*w)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return max_amt
        

       