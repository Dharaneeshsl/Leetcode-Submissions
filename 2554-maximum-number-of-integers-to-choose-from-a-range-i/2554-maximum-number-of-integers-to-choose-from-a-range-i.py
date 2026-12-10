class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        banned=set(banned)
        count=0
        for i in range(1,n+1):
            if i not in banned and maxSum>=i:
                maxSum-=i
                count+=1
            elif i>maxSum:
                break
        return count
