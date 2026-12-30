class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=""
        for i in s:
            i=i.replace(" ","")
            for j in i:
                if j.isalnum():
                    a+=j.lower()
        z,y=0,len(a)-1
        while z<y:
            if a[z]!=a[y]:
                return False
            z+=1
            y-=1
        return True
                