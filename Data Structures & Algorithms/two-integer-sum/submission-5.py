class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        l=0
        r=len(nums)-1

        while l<r:
            if nums[l]+nums[r]==target:
                return [l,r]
            elif nums[l]+nums[r]>target:
                r-=1
            else:
                l+=1
        '''
        '''
        h={}
        for i,j in enumerate(nums):
            h[j]=i

        for i in range(len(nums)):
            if (target - nums[i]) in h and h[target - nums[i]]!=i:
                return [min(i,h[target-nums[i]]),max(i,h[target-nums[i]])] 
        '''

        hash = {}
        for i in range(len(nums)):
            if target-nums[i] in hash:
                return [min(i, hash[target-nums[i]]),
                max(i, hash[target-nums[i]])]
            hash[nums[i]]=i