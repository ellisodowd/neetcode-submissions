class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for i, word in enumerate(strs):
            s_word = "".join(sorted(word))
            if s_word in dic:
                dic[s_word].append(word)
            else:
                dic[s_word] = [word]
        return list(dic.values())