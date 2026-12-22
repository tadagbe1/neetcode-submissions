from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        count = 0
        visited = set()
        rows, cols = len(grid), len(grid[0])

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            while q:
                r, c = q.popleft()
                directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
                for (dr, dc) in directions:
                    if r + dr >= 0 and c + dc >=0 and r + dr < rows and c + dc < cols and (r+dr, c+dc) not in visited:
                        visited.add((r+dr, c+dc))
                        if grid[r+dr][c+dc] == '1':
                            q.append((r+dr, c+dc))
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1' and (r, c) not in visited:
                    visited.add((r, c))
                    count += 1
                    bfs(r, c)
                    
                elif grid[r][c] == '0' and (r, c) not in visited:
                    visited.add((r, c))
        return count


        


            

            


        
        




            