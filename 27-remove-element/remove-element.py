class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        a=0
        while a<len(nums):
            if nums[a]==val:
                nums.remove(nums[a])
            else:
                a+=1
    