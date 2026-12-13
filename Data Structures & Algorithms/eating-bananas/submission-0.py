from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_piles = max(piles)
        search_space = range(1, max_piles + 1)

        left = 0
        right = len(search_space) - 1
        min_rate = max_piles

        while left <= right:
            mid = left + (right - left) // 2
            time = self.compute_time(piles, search_space[mid])
            if time <= h:
                min_rate = min(min_rate, search_space[mid])
                right = mid - 1
            else:
                left = mid + 1
        
        return min_rate



    def compute_time(self, piles, rate):
        return sum(ceil(pile / rate) for pile in piles)
        