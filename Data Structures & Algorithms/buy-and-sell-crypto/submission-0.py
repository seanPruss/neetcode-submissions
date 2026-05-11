class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        start = 0
        for end in range(len(prices)):
            while prices[start] > prices[end]:
                start += 1
            current_profit = prices[end] - prices[start]
            max_profit = max(max_profit, current_profit)
        return max_profit