class Solution:
    def longestSubarray(self,nums:List[int])->int:
        n=len(nums)
        l=[1]*n
        r=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                l[i]=l[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                r[i]=r[i+1]+1
        ans=max(l)
        for i in range(n):
            a=l[i-1] if i>0 else 0
            b=r[i+1] if i<n-1 else 0
            ans=max(ans,a+1,b+1)
            if 0<i<n-1 and nums[i-1]<=nums[i+1]:
                ans=max(ans,a+b+1)
        return ans