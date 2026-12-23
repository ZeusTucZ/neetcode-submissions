class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(board, r, c, word, i, visited):
            if i >= len(word):
                return True

            if r < 0 or r >= len(board) or c < 0 or c >= len(board[r]) or (r, c) in visited:
                return False

            if word[i] == board[r][c]:
                visited.add((r, c))

                res =  (dfs(board, r + 1, c, word, i + 1, visited) or
                    dfs(board, r - 1, c, word, i + 1, visited) or 
                    dfs(board, r, c + 1, word, i + 1, visited) or 
                    dfs(board, r, c - 1, word, i + 1, visited))

                if not res:
                    visited.remove((r, c))

                return res
            
            return False

        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == word[0]:
                    if dfs(board, r, c, word, 0, set()):
                        return True

        return False