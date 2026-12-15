class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        def dfs(grid, r, c, visited):
            ROW, COL = len(grid), len(grid[0])
            if (min(r, c) < 0) or ((r, c) in visited) or (r > ROW-1) or (c > COL-1) or (grid[r][c] == 1):
                return 0
            if (r == ROW-1 and c == COL-1):
                return 1
            visited.add((r, c))
            count = 0
            count += dfs(grid, r+1, c, visited)
            count += dfs(grid, r-1, c, visited)
            count += dfs(grid, r, c-1, visited)
            count += dfs(grid, r, c+1, visited)

            visited.remove((r, c))

            return count
        return dfs(grid, 0, 0, set())


            