class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        print(d)
        for keys,valuse in d.items():
            if valuse==1:
                if k==1:
                    return keys
                else:
                    k-=1 
        return ""