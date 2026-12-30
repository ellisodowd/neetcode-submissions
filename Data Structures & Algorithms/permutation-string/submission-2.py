from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map1 = defaultdict(int)
        map2 = defaultdict(int)
        n1 = len(s1)
        n2 = len(s2)
        for letter in s1:
            map1[letter] += 1
        i = 0
        while i < n2:
            map2[s2[i]] += 1
            if i >= n1:
                if map2[s2[i-n1]] == 1:
                    del map2[s2[i-n1]]
                else:
                    map2[s2[i-n1]] -= 1
            if i >= n1 - 1:
                valid = True
                for key, value in map2.items():
                    if map1[key] != value:
                        valid = False
                if valid:
                    return True
            i+= 1
        return False