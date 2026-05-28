class Solution:

    def encode(self, strs: List[str]) -> str:
        size = []
        for i in strs:
            l = len(i)
            size.append(l)

        res=""
        for i in size:
            res+= str(i)+","
        res+="#"
        for i in strs:
            res+=i
        return res
    def decode(self, s: str) -> List[str]:
        res=[]
        size=[]
        i=0
        while s[i]!="#":
            cur=""
            while s[i]!=",":
                cur+=s[i]
                i+=1
            size.append(int(cur))
            i+=1
        i+=1

        for j in size:
            res.append(s[i: i+j])
            i+=j
        return res 
