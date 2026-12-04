class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        from collections import Counter
        n=len(grid)
        rows=Counter(tuple(r) for r in grid)
        ans=0
        for j in range(n):
            col=tuple(grid[i][j] for i in range(n))
            ans+=rows[col]
        return ans