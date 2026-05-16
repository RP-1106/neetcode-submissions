class Solution:
    def isPalindrome(self, s: str) -> bool:
        if s=="":
            return True

        s_d=""
        for i in s:
            if i.isalnum()==True:
                s_d+=i.lower()
            else:
                continue
        if s_d == s_d[::-1]:
            return True
        else:
            return False
        