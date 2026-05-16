class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #map char count of each string to list of anagrams (hashmap)

        for s in strs:
            count = [0] * 26 #from a to z

            for c in s:
                count[ord(c)-ord("a")] +=1

            res[tuple(count)].append(s)
        return res.values()
                