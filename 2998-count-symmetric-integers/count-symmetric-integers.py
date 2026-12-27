class Solution(object):
    def countSymmetricIntegers(self, low, high):
        count=0
        for i in range(low,high+1):
            i=str(i)
            if len(i)%2!=0:
                continue
            length=len(i)//2
            first=i[:length]
            second=i[length:]
            if sum(map(int,first))==sum(map(int,second)):
                count+=1
        return count        