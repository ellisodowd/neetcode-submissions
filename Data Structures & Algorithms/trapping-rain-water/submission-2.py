class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        water = 0
        i = 0

        L_max = [0]*n
        R_max = [0]*n
        biggest_L = 0
        biggest_R = 0
        for i, h in enumerate(height):
            biggest_L = max(h, biggest_L)
            L_max[i] = biggest_L
            right = n-i-1
            biggest_R = max(height[right], biggest_R)
            R_max[right] = biggest_R
       
        # print(L_max, R_max)
        for i, h in enumerate(height):
            if i > 0 and i < n-1:
                water += max(min(L_max[i-1], R_max[i+1])-height[i], 0)
                # print(min(L_max[i-1], R_max[i+1]))
        
        return water
            



        

        