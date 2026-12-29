class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        # a=[]
        # for i in nums:
        #     if i not in a:
        #         a.append(i)
        #     else:
        #         if len(a)-a.index(i)<=k:
        #             return True
        #         a[a.index(i)]=-1
        #         a.append(i)
        # return False

        d={}
        key=False
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]=i
            else:
                
                if i-d[nums[i]]<=k:
                    return True
                else:
                    d[nums[i]]=i
                    key=False

        return key
