class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums=set(nums)
        count=0
        add=1
        for i in nums:
            if i-1 in nums:
                continue
            else:
                while i+1 in nums:
                    add+=1
                    i+=1
                if count<add:
                    count=add
            add=1
        return count
                    
