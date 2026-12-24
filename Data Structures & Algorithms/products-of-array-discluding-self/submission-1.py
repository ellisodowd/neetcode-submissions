class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [1]*n
        left_prod = 1
        right = [1]*n
        right_prod = 1
        for i in range(n):
            j = n-i-1
            left_prod = left_prod*nums[i]
            right_prod = right_prod*nums[j]
            left[i] = left_prod
            right[j] = right_prod
        results = [1]*n
        results[0] = right[1]
        results[n-1] = left[n-2]
        for i in range(n-1)[1:]:
            results[i] = left[i-1] * right[i+1]
        return results