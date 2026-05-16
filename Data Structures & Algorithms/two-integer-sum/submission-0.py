class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #check if target-smaller_index is a valid index or not
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return [min(i,j),max(i,j)]

                