class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1=list(set(nums1))
        nums2=list(set(nums2))
        arr=[]
        for i in nums1:
            if i in nums2:
                arr.append(i)
        return arr