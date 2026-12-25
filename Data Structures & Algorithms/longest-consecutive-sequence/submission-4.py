class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best = 0
        hashset = set()
        for num in nums:
            hashset.add(num)

        seen = set()
        for num in nums:
            if num in seen:
                continue
            else:
                seen.add(num)
            if num-1 in hashset:
                continue #abort
            current_num = num
            current_score = 1
            #if we are at a beginning
            while current_num+1 in hashset:
                current_score += 1
                current_num += 1
            best = max(current_score, best)
            
        return best


        