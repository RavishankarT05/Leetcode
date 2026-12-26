class Solution(object):
    def lengthOfLongestSubstring(self, s):
        a=[]
        ans=0
        for i in s:
            if i in a:
                a=a[a.index(i)+1:]
            a.append(i)
            if ans<len(a):
                ans=len(a)
        return ans