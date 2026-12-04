class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i=0
        for x in range(len(nums)):
            if nums[x]!=0:
                nums[i]=nums[x]
                i+=1
        for x in range(i,len(nums)):
            nums[x]=0