class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        a,b=0,len(nums)-1
        first=-1
        while a<=b:
            mid=(a+b)//2
            if nums[mid]==target:
                first=mid
                b=mid-1
            elif nums[mid]<target:
                a=mid+1
            else:
                b=mid-1

        a,b=0,len(nums)-1
        last=-1
        while a<=b:
            mid=(a+b)//2
            if nums[mid]==target:
                last=mid
                a=mid+1
            elif nums[mid]<target:
                a=mid+1
            else:
                b=mid-1
        return first,last










        # a,b=0,len(nums)-1
        # mid=-5
        # n=1
        # while a<=b:
        #     mid=(a+b)//2
        #     if nums[mid]==target:
        #         n=0
        #         break
        #     elif nums[mid]<target:
        #         a=mid+1
        #     else:
        #         b=mid-1
        # a=mid
        # b=mid
        # if n==1:
        #     return -1,-1
        # while 0<a:
        #     if nums[a]==target:
        #         a-=1
        #     else:
        #         a+=1
        #         break
        # while b>len(nums):
        #     if nums[b]==target:
        #         b+=1
        #     else:
        #         b-=1
        #         break
        # return a,b

        # a,b=-1,-1
        # if target in nums:
        #     a=nums.index(target)
        #     nums[a]=-1
        # else:
        #     return a,b
        # if target in nums:
        #     b=nums.index(target)
        #     nums[b]=-1
        # else:
        #     return a,b
        # return a,b
        # a,b=0,len(nums)-1
        # while a<b:
        #     if nums[a]==target:
        #         pass
        #     else:
        #         a+=1
        #     if nums[b]==target:
        #         pass
        #     else:
        #         b-=1
        #     if nums[a]==target and nums[b]==target:
        #         return a,b
        # return -1,-1