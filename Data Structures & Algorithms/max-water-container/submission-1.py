class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        L = 0
        R = n-1
        best = 0
        while L<R:
            L_height = heights[L]
            R_height = heights[R]
            best = max(best, (R-L)*min(L_height, R_height))
            if L_height > R_height:
                R-=1
            else:
                L+=1
        return best

        