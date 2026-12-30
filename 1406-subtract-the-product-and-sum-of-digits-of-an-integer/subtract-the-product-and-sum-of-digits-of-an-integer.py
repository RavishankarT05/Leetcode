class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        n=list(map(int,str(n)))
        pr=1
        for i in n:
            pr*=i
        return pr-sum(n)