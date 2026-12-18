class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        bink = {}
        for i, num in enumerate(nums):
            if target-num in bink:
                return [bink[target-num], i]
            bink[num] = i