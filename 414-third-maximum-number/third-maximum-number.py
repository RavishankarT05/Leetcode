class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums=list(set(nums))
        nums.sort()
        print(nums)
        if len(nums)==1:
            return nums[-1]
        elif len(nums)==2:
            return nums[-1]
        else:
            return nums[-3]