class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        a,b=0,1
        max=0
        while a<len(prices) and b<len(prices):
            if prices[b]<prices[a]:
                a+=1
                b=a+1
            else:
                if max<prices[b]-prices[a]:
                    max=prices[b]-prices[a]
                b+=1
        return max

            