class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} #count occurrences of each value
        freq = [ [] for i in range( len(nums)+1)] #same size as input array (index = count of elt, value = num occurent)

        for n in nums:
            count[n] = 1+count.get(n,0)
        for n, c in count.items():
            freq[c].append(n) #n occurs c times

        res = []
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)

                if len(res)==k:
                    return res

        