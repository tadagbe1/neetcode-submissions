class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        visited = set()
        fruits = set()
        rows, cols = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        # find the initial rotting elements
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                    visited.add((r, c))
                if grid[r][c] == 1:
                    fruits.add((r, c))
        if not q:
            if len(fruits)!=0:
                return -1
            else:
                return 0
        

        i_rotting = len(q)

        time = -1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if min(nr, nc) < 0 or nr >= rows or nc >= cols or grid[nr][nc] in (0, 2) or (nr, nc) in visited:
                        continue
                    if grid[nr][nc] == 1:
                        q.append((nr, nc))
                        visited.add((nr, nc))
            time += 1
        if len(visited) - i_rotting == len(fruits):
            return time 
        return -1

                



        