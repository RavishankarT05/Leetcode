class Solution(object):
    def maxSubArray(self, nums):
        sum=0
        max=min(nums)
        for i in nums:
            sum+=i
            if max<sum:
                max=sum
            if sum<0:
                sum=0
        return max
        
        