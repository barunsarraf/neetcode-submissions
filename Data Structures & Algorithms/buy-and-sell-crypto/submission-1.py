"""

6

[10,1,5,6,7,1]
  7


[10,8,7,5,2]2      



"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        current_max = prices[-1]

        for i in range(len(prices)-2,-1,-1):
            if prices[i]<current_max:
                max_profit = max(abs(current_max-prices[i]),max_profit)

            current_max = max(current_max,prices[i])
        return max_profit