class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        visited = set()

        def bfs(r, c):
            if (r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]) or (r, c) in visited or grid[r][c] == -1):
                return

            q.append([r, c])
            visited.add((r, c))

        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 0:
                    q.append([r, c])
                    visited.add((r, c))

        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()

                grid[r][c] = dist

                bfs(r + 1, c)
                bfs(r - 1, c)
                bfs(r, c + 1)
                bfs(r, c - 1)

            dist += 1