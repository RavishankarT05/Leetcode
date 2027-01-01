class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        arr=[]
        a=0
        while a<len(nums):
            if nums[a] not in arr:
                arr.append(nums[a])
                a+=1
            else:
                nums.remove(nums[a])
        
