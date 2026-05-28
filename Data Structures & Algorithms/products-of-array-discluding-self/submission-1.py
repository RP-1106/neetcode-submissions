class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[0]*len(nums)

        pre=[1]
        suff=[1]
        for i in range(1,len(nums)):
            prod = nums[i-1]*pre[i-1]
            pre.append(prod)

        for j in range(1,len(nums)):
            prod = nums[-j]*suff[-j]
            suff.insert(0,prod)

        print(pre)
        print(suff)

        for k in range(len(pre)):
            res[k] = pre[k]*suff[k]

        return res