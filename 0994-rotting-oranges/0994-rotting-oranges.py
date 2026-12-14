from queue import Queue
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        q=Queue()
        freshoranges=0
        minutes=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    freshoranges+=1
                elif grid[i][j]==2:
                    q.put((i,j))
                
        if freshoranges==0:
            return 0
        directions=[[1,0],[0,1],[-1,0],[0,-1]]
        while not q.empty():
            size=q.qsize()
            for _ in range(size):
                x=q.get()
                for i in directions:
                    a=x[0]+i[0]
                    b=x[1]+i[1]
                    if 0 <= a < row and 0 <= b < col and grid[a][b] == 1:
                        grid[a][b]=2
                        freshoranges-=1
                        q.put((a,b))
            if not q.empty():
                minutes += 1
        if freshoranges==0:
            return minutes
        else:
            return -1
        
                

