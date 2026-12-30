class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        arr=[]
        for i in range(numRows):
            a=[]
            count=1
            for j in range(i+1):
                a.append(count)
                count=count*(i-j)//(j+1)
            arr.append(a)
        return arr