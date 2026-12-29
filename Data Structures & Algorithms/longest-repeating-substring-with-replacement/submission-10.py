class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        n = len(s)
        if n < 1:
            return 0
        L = 0
        R = 0
        holding = [0]*26
        while R<n:
            letter = s[R]
            letter_index = ord(letter)-65
            holding[letter_index] +=1
            most_freq = max(holding)

            if sum(holding)-most_freq <= k:
                best = max(best, sum(holding))
            else:
                while sum(holding)-most_freq > k:
                    holding[ord(s[L])-65]-=1
                    L+=1
            R+=1
        return best
            





