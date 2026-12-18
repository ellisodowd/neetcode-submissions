class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        if n != len(t):
            return False
        s_chars = {}
        t_chars = {}
        for letter in s.lower():
            s_chars[letter] = s_chars.get(letter, 0)+1
        for letter in t.lower():
            t_chars[letter] = t_chars.get(letter, 0)+1

        return s_chars == t_chars