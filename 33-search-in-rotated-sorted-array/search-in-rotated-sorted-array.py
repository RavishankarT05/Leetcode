class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                return m
            elif nums[l]<=nums[m]:
                if nums[l]<=target and nums[m]>=target:
                    r=m-1
                else:
                    l=m+1
            else:
                if nums[m]<=target and nums[r]>=target:
                    l=m+1
                else:
                    r=m-1
        return -1

        # left=0
        # right=len(nums)-1
        # while left<=right:
        #     mid=(right+left)//2
        #     if nums[mid]==target:
        #         return mid
        #     elif nums[left]<=nums[mid] : 
        #         if (nums[left]<=target and target<=nums[mid]):
        #             right=mid-1
        #         else:
        #             left=mid+1
        #     else:
        #         if target>=nums[mid] and nums[right]>=target:
        #             left=mid+1
        #         else:
        #             right=mid-1
        # return -1
                
        
        