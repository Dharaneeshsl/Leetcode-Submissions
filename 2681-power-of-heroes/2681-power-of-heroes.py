class Solution:
    def sumOfPower(self,nums):
        nums.sort()
        ans=s=0
        for x in nums:
            ans+=x**2*(x+s)
            s=(2*s+x)%(10**9+7)
        return ans%(10**9+7)