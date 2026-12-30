class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        length=0
        for i in reversed(s):
            if i!=" ":
                length+=1
            elif length>0:
                return length
        return length
                