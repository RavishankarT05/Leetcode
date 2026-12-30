class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        count=0
        for i in sentences:
            space=i.count(" ")
            if count<space:
                count=space
        return count+1