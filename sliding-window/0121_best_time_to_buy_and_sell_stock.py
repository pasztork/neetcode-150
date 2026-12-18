class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        min_buy = prices[0]
        for p in prices:
            max_profit = max(max_profit, p - min_buy)
            min_buy = min(min_buy, p)
        return max_profit


s = Solution()
assert s.maxProfit([10, 1, 5, 6, 7, 1]) == 6
assert s.maxProfit([10, 8, 7, 5, 2]) == 0
