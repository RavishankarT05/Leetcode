class Solution(object):
    def containsDuplicate(self, nums):
        # return len(nums)!=len(set(nums))
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                return True
        return False