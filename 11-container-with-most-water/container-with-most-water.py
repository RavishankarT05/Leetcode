class Solution:
    def maxArea(self, height: list[int]) -> int:
        a,b=0,len(height)-1
        max=0
        while a<b:
            if height[a]<height[b]:
                if max<(b-a)*height[a]:
                    max=(b-a)*height[a]
                a+=1
            else:
                if max<(b-a)*height[b]:
                    max=(b-a)*height[b]
                b-=1
            print(max)
        return max
                