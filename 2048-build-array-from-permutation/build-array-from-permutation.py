class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        arr=nums[:]
        for i in range(len(nums)):
            arr[i]=nums[nums[i]]
        return arr