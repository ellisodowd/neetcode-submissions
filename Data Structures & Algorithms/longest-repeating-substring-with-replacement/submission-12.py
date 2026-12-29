class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        letters = [0]*26
        L = 0
        top_freq = 0
        best = 0
        for i in range(len(s)):
            letter_index = ord(s[i])-65
            letters[letter_index] += 1
            top_freq = max(top_freq, letters[letter_index])
            while i-L+1-top_freq > k:
                left = ord(s[L])-65
                letters[left] -= 1
                L += 1
            best = max(i-L+1, best)
            
        return best



            





