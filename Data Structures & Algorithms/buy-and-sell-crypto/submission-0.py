class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        return self.divide_et_impera(prices)[0]
    
    def divide_et_impera(self, prices: List[int]) -> List[int]:
        # Base case: single day -> [max_profit, min_price, max_price]
        if len(prices) == 1:
            return [0, prices[0], prices[0]]
        
        mid = len(prices) // 2
        left = self.divide_et_impera(prices[:mid])
        right = self.divide_et_impera(prices[mid:])
        
        profit_together = right[2] - left[1]
        max_profit = max(left[0], right[0], profit_together)
        overall_min = min(left[1], right[1])
        overall_max = max(left[2], right[2])
        
        return [max_profit, overall_min, overall_max]