class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #set for numbers
        numSet = set(nums)

        #longest consecutive sequence length
        longest=0

        for n in nums:
            #check if its the start of a sequence
            if (n-1) not in numSet:
                length=0
                #if n=4, check if 5,6,7... is in numSet and increment length accordingly
                while (n+length) in numSet:
                    length+=1
                longest = max(length, longest)
        return longest

