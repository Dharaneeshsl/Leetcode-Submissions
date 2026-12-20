class Solution:
    def calculateScore(self,word,chars,limits):
        s=0
        for i in range(len(chars)):
            s+=min(word.count(chars[i]),limits[i])
        return s