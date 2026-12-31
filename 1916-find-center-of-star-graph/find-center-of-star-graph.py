class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for i in edges:
            for j in i:
                if j not in d:
                    d[j]=1
                else:
                    d[j]+=1
        maxv=max(d,key=d.get)
        return maxv