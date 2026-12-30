class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        count=0
        for i in accounts:
            s=sum(i)
            if count<s:
                count=s
        return count