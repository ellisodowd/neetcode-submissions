class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        bink = {}
        for i, num in enumerate(nums):
            bink[num] = i
        for i, num in enumerate(nums):
            if target-num in bink:
                id =  bink[target-num]
                if id != i:
                    return [i, bink[target-num]]