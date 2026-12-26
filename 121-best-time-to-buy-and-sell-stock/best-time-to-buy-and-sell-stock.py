class Solution(object):
    def maxProfit(self, prices):
        a,b=0,1
        ans=0
        while a<len(prices) and b<len(prices):
            if prices[a]>prices[b]:
                a=b
                b+=1
            else:
                if ans<prices[b]-prices[a]:
                    ans=prices[b]-prices[a]
                b+=1
        return ans
