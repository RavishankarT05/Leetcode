class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        a=nums[:]
        for i in nums:
            a.append(i)
        return a