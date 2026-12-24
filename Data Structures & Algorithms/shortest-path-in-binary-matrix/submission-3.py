class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        q.append((0, 0, 1))
        visited = set()
        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1), (1, -1), (1, 1), (-1, 1), (-1, -1)
        ]
        while q:
            r, c, length = q.popleft()
            if min(r, c) < 0 or max(r, c) >=n or grid[r][c]:
                continue
            if r == n-1 and c == n-1:
                return length
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr, nc) not in visited:
                    q.append((nr, nc, length+1))
                    visited.add((nr, nc))
        return -1

            
            


        