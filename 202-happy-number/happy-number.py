class Solution(object):
    def isHappy(self, n):
        for i in range(10):
            n=list(map(int,str(n)))
            n=[n**2 for n in n]
            n=sum(n)
            if n==1:
                return True
        return False