class Solution(object):
    def twoSum(self, nums, target):
        d={}
        for i in range(len(nums)):
            if target-nums[i] in d:
                return d[target-nums[i]],i
            d[nums[i]]=i







    #     for i in range(len(nums)-1):
    #         for j in range(i+1,len(nums)):
    #             if nums[i]+nums[j]==target:
    #                 return [i,j]
        # num=sorted(nums)
        # a,b=0,len(num)-1
        # while True:
        #     if (num[a]+num[b])==target:
        #         c=nums.index(num[a])
        #         nums[c]=-1
        #         d=nums.index(num[b])
        #         return [c,d]
        #     elif (num[a]+num[b])<target:
        #         a+=1
        #     elif (num[a]+num[b])>target:
        #         b-=1
        # d={}
        # for i in range(len(nums)):
        #     if target-nums[i] in d:
        #         return i,d[target-nums[i]]
        #     d[nums[i]]=i
        