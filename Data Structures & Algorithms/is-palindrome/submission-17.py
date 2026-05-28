class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        s = s.lower()
        l=0
        r=len(s)-1

        while l<=r:
            if s[l].isalnum()==True and s[r].isalnum()==True and s[l]!=s[r]:
                return False
            if s[l]==s[r]:
                l+=1
                r-=1
            elif s[l].isalnum()==False:
                l+=1
            else:
                r-=1
        return True
        '''

        l = 0
        r = len(s)-1
        s = s.lower()

        while l<=r:
            while l<=r and s[l].isalnum()==0:
                l+=1
            while l<=r and s[r].isalnum()==0:
                r-=1
            if l<=r and s[l]!=s[r]:
                return False
            else:
                l+=1
                r-=1
        return True
