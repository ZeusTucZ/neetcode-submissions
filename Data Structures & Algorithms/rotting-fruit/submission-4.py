class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = ((0, 1), (0, -1), (1, 0), (-1, 0))
        q = deque()
        visited = set()

        def bfs(r, c):
            if (r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]) or (r, c) in visited or grid[r][c] == 0):
                return False

            grid[r][c] = 2
            q.append([r, c])
            visited.add((r, c))
            return True
        
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 2:
                    q.append([r, c])
                    visited.add((r, c))

        count = 0
        while q:
            result = False
            for i in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    if bfs(r + dr, c + dc):
                        result = True

            if result:
                count += 1

        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 1:
                    return -1

        return count

