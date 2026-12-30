class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        length = len(board)

        def intToPos(square):
            n = length
            r = (square - 1) // n
            c = (square - 1) % n
            if r % 2 == 1:
                c = n - 1 - c
            r = n - 1 - r
            return r, c

        visit = set()
        q = deque()

        q.append([1, 0])

        while (q):
            curr, moves = q.popleft()

            for i in range(1, 7):
                next = curr + i
                m, n = intToPos(next)

                if board[m][n] != -1:
                    next = board[m][n]

                if next == length * length:
                    return moves + 1
                
                if next not in visit:
                    visit.add(next)
                    q.append([next, moves + 1])
        return -1

        