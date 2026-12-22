class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        L = 0
        R = n-1
        s = s.lower()
        while L<R:
            if not s[L].isalnum():
                L+=1
            elif not s[R].isalnum():
                R-=1
            else:
                if s[L] != s[R]:
                    return False
                L+=1
                R-=1
        return True
        