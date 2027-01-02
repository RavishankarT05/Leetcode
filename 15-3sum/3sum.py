class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        arr=[]
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            a=i
            b=i+1
            c=len(nums)-1
            while b<c:
                if nums[a]+nums[b]+nums[c]==0:
                    arr.append([nums[a],nums[b],nums[c]])
                    b+=1
                    c-=1
                    while nums[b]==nums[b-1] and b<c:
                        b+=1
                    while nums[c]==nums[c+1] and b<c:
                        c-=1
                elif  nums[a]+nums[b]+nums[c]<0:
                    b+=1
                    while nums[b]==nums[b-1] and b<c:
                        b+=1
                else:
                    c-=1
                    while nums[c]==nums[c+1] and b<c:
                        c-=1
        return arr