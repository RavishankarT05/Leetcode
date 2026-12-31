class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                if d[i]>=len(nums)//2:
                    return i
                else:
                    d[i]+=1
        return nums[-1]