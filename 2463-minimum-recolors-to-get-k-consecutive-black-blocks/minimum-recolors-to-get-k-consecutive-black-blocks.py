class Solution(object):
    def minimumRecolors(self, blocks, k):
        ans=[]
        count=0
        a,b=0,0
        while b<len(blocks) and a<len(blocks):
            if k<=b-a:
                ans.append(count)
                if blocks[a]=="W":
                    count-=1
                a+=1
            if blocks[b]=="W":
                count+=1
            b+=1
        ans.append(count)
        print(ans)
        return min(ans)
