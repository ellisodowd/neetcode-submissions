import bisect
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def run(k):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/k)
            return hours

        highest = max(piles)
        lowest = 1
        middle = (highest+lowest)//2
        i = 0
        attempt = run(middle)
        while lowest!=highest:
            print(middle)
            middle = (highest+lowest)//2
            attempt = run(middle)
            if h >= attempt:
                highest = middle
            else:
                lowest = middle+1
        return highest





