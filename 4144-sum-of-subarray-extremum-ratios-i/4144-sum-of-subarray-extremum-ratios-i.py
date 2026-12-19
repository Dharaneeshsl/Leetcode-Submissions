class Solution:
    def extremumRatioSum(self,nums:list[int])->float:
        ans=0
        for i in range(len(nums)):
            mx=mn=nums[i]
            for j in range(i,len(nums)):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])
                ans+=mx/mn
        return ans