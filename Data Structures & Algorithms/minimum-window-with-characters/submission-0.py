class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="":
            return ""

        d1={}
        window={}

        for c in t:
            d1[c] = 1+d1.get(c,0)

        have, need =0, len(d1)
        res, resLen = [-1,-1] , float("infinity")
        l=0

        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c,0)

            if c in d1 and window[c] == d1[c]:
                have+=1

            while have==need:
                if (r-l+1) < resLen:
                    res = [l,r]
                    resLen = (r-l+1)
                window[s[l]] -= 1
                if s[l] in d1 and window[s[l]]<d1[s[l]]:
                    have-=1
                l+=1
        l,r = res
        return s[l:r+1] if resLen!=float("infinity") else ""