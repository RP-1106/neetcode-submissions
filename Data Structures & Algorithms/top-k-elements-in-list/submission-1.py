class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        num_to_count = {}
        count_to_num = defaultdict(list)

        for i in nums:
            num_to_count[i] = num_to_count.get(i,0)+1
        for key,v in num_to_count.items():
            count_to_num[v].append(key)

        m = max(count_to_num.keys())
        res = []
        while k>0:
            if m in count_to_num:
                for i in count_to_num[m]:
                    if k>0:
                        res.append(i)
                        k-=1
                    else:
                        break
            m-=1
        return res



