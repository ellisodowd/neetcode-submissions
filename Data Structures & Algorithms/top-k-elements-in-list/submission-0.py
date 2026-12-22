class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for num in nums:
            d[num] = d.get(num, 0) + 1
        s_d = sorted(d, key=d.get, reverse=True)
        return s_d[:k]
            