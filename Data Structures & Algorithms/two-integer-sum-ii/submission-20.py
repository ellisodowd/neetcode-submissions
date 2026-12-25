from bisect import bisect_left
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        L = 0
        R = n-1
        while L<R:
            total = numbers[R] + numbers[L]
            if total == target:
                return [L+1, R+1]
            if total > target:
                R-=1
            else:
                L+=1
        return
            