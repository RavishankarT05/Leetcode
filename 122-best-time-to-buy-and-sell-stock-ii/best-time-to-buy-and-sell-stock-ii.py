class Solution(object):
    def maxProfit(self, prices):
        a,b=0,1
        ans=0
        while a<len(prices)-1 and b<len(prices)-1:
            if prices[a]>prices[b]:
                a=b
                b+=1
            else:
                if prices[b]<prices[b+1]:
                    b+=1
                else:
                    ans+=prices[b]-prices[a]
                    a=b+1
                    b=a+1
        if prices[-1]-prices[a]>0:
            ans+=prices[-1]-prices[a]
        return ans
        