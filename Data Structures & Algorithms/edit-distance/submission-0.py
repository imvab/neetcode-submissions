class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        mat = [[0 for i in range(len(word2) + 1)] for j in range(len(word1) + 1)]

        for i in range(len(word1) + 1):
            mat[i][0] = i

        for j in range(len(word2) + 1):
            mat[0][j] = j

        for r in range(1, len(word1) + 1):
            for c in range(1, len(word2) + 1):
                if word1[r - 1] == word2[c - 1]:
                    mat[r][c] = mat[r - 1][c - 1]
                else:
                    mat[r][c] = 1 + min(mat[r - 1][c], mat[r - 1][c - 1], mat[r][c - 1])

        return mat[-1][-1]