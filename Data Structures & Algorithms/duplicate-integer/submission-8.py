class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
        l = list()
        for i in nums:
            if i in l:
                return True
            l.append(i)
        return False
        '''

        h = set(nums)
        return True if len(h)<len(nums) else False
