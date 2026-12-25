class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        middle = n//2
        mn = 0
        mx = n
        while abs(mx-mn) > 1:
            if target == nums[middle]:
                return middle
            elif target > nums[middle]:
                mn = middle
            else:
                mx = middle
            middle = (mx-mn)//2 + mn
        return middle if nums[middle] == target else -1


