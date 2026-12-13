class Solution:
    def validCh(self,ele):
        if ele.isalnum():
            return True
        return False

    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        res = ""
        for ch in s:
            if self.validCh(ch):
                res+=ch
        print(res)
        return res == res[::-1]
