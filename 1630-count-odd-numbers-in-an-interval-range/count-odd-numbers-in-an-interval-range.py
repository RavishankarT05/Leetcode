class Solution:
    def countOdds(self, low: int, high: int) -> int:
        count=0
        num=high-low
        if high%2==0 and low%2==0:
            return num//2
        else:
            return num//2+1
        
