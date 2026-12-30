class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        arr=[]
        for i in nums1:
            if i in nums2:
                arr.append(i)
                nums2.remove(i)
        return arr