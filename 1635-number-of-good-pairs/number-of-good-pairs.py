class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        d={}
        count=0
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for j in d.values():
            count+=j*(j-1)//2
        return count
