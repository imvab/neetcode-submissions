class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def canShip(cap):
            remaining_cap = cap
            ships = 1
            for w in weights:
                if remaining_cap >= w:
                    remaining_cap -= w
                else:
                    ships += 1
                    remaining_cap = cap - w
            return ships <= days

        L, R = max(weights), sum(weights)
        res = R
        while L <= R:
            M = (L + R) // 2
            if canShip(M):
                res = M
                R = M - 1
            else:
                L = M + 1
            print(L, R, M)
        return res

