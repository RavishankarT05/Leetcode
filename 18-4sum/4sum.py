class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        print(nums)
        arr=[]
        for h in range(len(nums)-3):
            if h>0 and nums[h]==nums[h-1]:
                continue
            i=h+1
            while i<len(nums)-2:
                if i>h+1 and nums[i]==nums[i-1]:
                    i+=1
                    continue
                j=i+1
                k=len(nums)-1
                while j<k:
                    s=nums[h]+nums[i]+nums[j]+nums[k]
                    if s==target:
                        arr.append([nums[h],nums[i],nums[j],nums[k]])
                        j+=1
                        k-=1
                        while j<k and nums[j]==nums[j-1]:
                            j+=1
                        while j<k and nums[k]==nums[k+1]:
                            k-=1
                    elif s<target:
                        j+=1
                        while j<k and nums[j]==nums[j-1]:
                            j+=1
                    else:
                        k-=1
                        while j<k and nums[k]==nums[k+1]:
                            k-=1
                i+=1
        return arr

