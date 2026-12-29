class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = float('inf')
        best_difference = 0
        for price in prices:
            low = min(low, price)
            best_difference = max(best_difference, price-low)
        return best_difference