class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        if "0000" in deadends:
            return -1

        def children(x):
            c = []
            for i in range(4):
                digit = int(x[i])
                up = digit + 1 if digit != 9 else 0
                down = digit - 1 if digit != 0 else 9

                c.append(x[:i] + str(up) + x[i+1:])
                c.append(x[:i] + str(down) + x[i+1:])
            # print(c)
            return c

        q = deque()
        q.append(["0000", 0])
        visited = set(deadends)

        while(q):
            ele, moves = q.popleft()

            if ele == target:
                return moves

            for child in children(ele):
                if child not in visited:
                    q.append([child, moves + 1])
                    visited.add(child)

        return -1

        