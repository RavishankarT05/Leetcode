class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        a=0
        for i in range(len(nums1)):
            if nums1[i]==0:
                if n>0:

                    nums1[i]=nums2[a]
                    a+=1
                    n-=1
        nums1.sort()