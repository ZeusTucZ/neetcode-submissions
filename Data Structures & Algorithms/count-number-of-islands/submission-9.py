class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = ((0, 1), (0, -1), (1, 0), (-1, 0))

        def dfs(grid, r, c):
            if (r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]) or grid[r][c] == "0"):
                return

            grid[r][c] = "0"

            for dr, dc in directions:
                dfs(grid, r + dr, c + dc)

        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == "1":
                    count += 1
                    dfs(grid, r, c)

        return count