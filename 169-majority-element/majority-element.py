class Solution(object):
    def majorityElement(self, nums):
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
            if len(nums)/2<d[i]:
                return i
        
