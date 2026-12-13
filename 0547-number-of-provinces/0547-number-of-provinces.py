from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = [False] * n
        provinces = 0
        q = deque()
        def bfs(i):
            q.append(i)
            visited[i] = True
            while q:
                curr = q.popleft()
                for j in range(n):
                    if not visited[j] and isConnected[curr][j] == 1:
                        visited[j] = True
                        q.append(j)

        for i in range(n):
            if not visited[i]:
                bfs(i)
                provinces += 1

        return provinces