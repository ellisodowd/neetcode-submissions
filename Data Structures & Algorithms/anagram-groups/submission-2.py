class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)
        d = {}
        for word in strs:
            alpha = "".join(sorted(word))
            if alpha not in d:
                d[alpha] = [word]
            else:
                d[alpha].append(word)
        return list(d.values())




        