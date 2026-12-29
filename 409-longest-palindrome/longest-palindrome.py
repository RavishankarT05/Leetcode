class Solution(object):
    def longestPalindrome(self, s):
        d={}
        a=0
        b=0
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d.values():
            if i%2==0:
                b+=i
            else:
                b+=i-1
                a=1
        return b+a

        