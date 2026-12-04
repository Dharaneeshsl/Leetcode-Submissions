class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        res=sum(nums[:k])
        curr=sum(nums[:k])
        for i in range(k,len(nums)):
            curr=curr+nums[i]-nums[i-k]
            res=max(res,curr)
        return res/k

    