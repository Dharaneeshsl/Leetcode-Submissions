class Solution:
    def findPrefixScore(self, nums: list[int]) -> list[int]:
        ans=[]
        maxi=0
        total=0
        for num in nums:
            maxi=max(maxi,num)
            total+=num+maxi
            ans.append(total)
        return ans