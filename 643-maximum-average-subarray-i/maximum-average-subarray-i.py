class Solution(object):
    def findMaxAverage(self, nums, k):
        a,b=0,k
        ans=sum(nums[:k])
        anss=ans
        while b<len(nums):
            if anss<ans+nums[b]-nums[a]:
                anss=ans+nums[b]-nums[a]
            ans=ans+nums[b]-nums[a]
            a+=1
            b+=1
        return (anss+0.0)/k


