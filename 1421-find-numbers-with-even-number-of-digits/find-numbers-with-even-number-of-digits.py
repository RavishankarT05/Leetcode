class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for i in nums:
            arr=list(map(int,str(i)))
            if len(arr)%2==0:
                count+=1
        return count