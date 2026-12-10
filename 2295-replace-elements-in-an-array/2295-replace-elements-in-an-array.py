class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={v:i for i,v in enumerate(nums)}
        for a,b in operations:
            i=d.pop(a)
            nums[i]=b
            d[b]=i
        return nums
