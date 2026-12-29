class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        n = len(s)
        if n < 1:
            return 0
        L = 0
        R = 0
        best = 0
        while R<n:
            current = s[R]
            if current in seen:
                seen.remove(s[L])
                L+=1
                #do fuck shit
            else:
                seen.add(current)
                R+=1
                best = max(best, R-L)
        return best


