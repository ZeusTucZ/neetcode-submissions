class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()

        def dfs(r, c, i):
            if i >= len(word):
                return True

            if r < 0 or r >= len(board) or c < 0 or c >= len(board[r]) or (r, c) in visited or board[r][c] != word[i]:
                return False

            visited.add((r, c))

            res =  (dfs(r + 1, c, i + 1) or
                dfs(r - 1, c, i + 1) or 
                dfs(r, c + 1, i + 1) or 
                dfs(r, c - 1, i + 1))

            if not res:
                visited.remove((r, c))

            return res

        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True

        return False