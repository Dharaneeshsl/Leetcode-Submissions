class Solution:
    def countSubarrays(self,nums:list[int])->int:
        velnoratis=nums
        return len(velnoratis)-len(set(velnoratis))