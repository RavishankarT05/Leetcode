class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isnumeric():
                a.append(int(i))
        a=list(set(a))
        a.sort()
        if len(a)<=1:
            return -1
        print(a)
        return a[-2]