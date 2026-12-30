class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        def dfs(i, j, curr):
            if curr == word:
                return True

            if len(curr) > len(word):
                return False

            if i < 0 or j < 0 or i >= ROWS or j >= COLS or board[i][j] != word[len(curr)] or board[i][j] == '#':
                return False

            c = board[i][j]
            board[i][j] = '#'
            res = (dfs(i + 1, j, curr + c) or 
            dfs(i - 1, j, curr + c) or
            dfs(i, j + 1, curr + c) or
            dfs(i, j - 1, curr + c))
            board[i][j] = c
            return res

        for i in range(ROWS):
            for j in range(COLS):
                if dfs(i, j, ""):
                    return True
        return False