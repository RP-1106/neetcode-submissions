class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash = set(nums)
        res=0

        for i in nums:
            if (i-1) not in hash:
                l=0
                while (i+l) in hash:
                    l+=1
                res = max(res,l)
        return res

                

        