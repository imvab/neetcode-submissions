class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS = len(board)
        COLS = len(board[0])
        def dfs(r, c, i, word):
            if (i == len(word)):
                return True
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] != word[i]):
                return False

            temp = board[r][c]
            board[r][c] = '*'
            res = dfs(r + 1, c, i + 1, word) or dfs(r, c + 1, i + 1, word) or dfs(r - 1, c, i + 1, word) or dfs(r, c - 1, i + 1, word)
            board[r][c] = temp
            return res

        res = []
        for word in words:
            flag = False
            for r in range(ROWS):
                for c in range(COLS):
                    if flag:
                        break
                    if board[r][c] != word[0]:
                        continue
                    if dfs(r, c, 0, word):
                        res.append(word)
                        flag = True
                        break
        return res
