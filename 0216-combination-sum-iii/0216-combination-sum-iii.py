class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        
        def helper(start, curr, total):
            if total == n and len(curr) == k:
                res.append(curr[:])
                return
            
            if total > n or len(curr) > k:
                return
            
            for j in range(start, 10):
                curr.append(j)
                helper(j + 1, curr, total + j)
                curr.pop()
        
        helper(1, [], 0)
        return res