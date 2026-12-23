from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        visited = set()
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])

        def bfs(r, c):
            area = 0
            q = deque()
            q.append((r, c))
            visited.add((r, c))
            while q:
                r, c = q.popleft()
                area += 1 
                directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
                for (dr, dc) in directions:
                    nr, nc = r+dr, c+dc
                    if (nr in range(rows) and 
                        nc in range(cols) and 
                        (nr, nc) not in visited and 
                        grid[nr][nc] == 1
                    ):
                        q.append((nr, nc))     
                        visited.add((nr, nc))     
            return area

        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited:
                    if grid[r][c] == 1:
                        max_area = max(max_area, bfs(r, c))
                    else:
                        visited.add((r, c))
        return max_area
        
        