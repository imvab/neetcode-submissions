class CountSquares:

    def __init__(self):
        self.points = []
        self.pointsCount = defaultdict(int)
        

    def add(self, point: List[int]) -> None:
        self.points.append(point)
        self.pointsCount[tuple(point)] += 1
        

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point[0], point[1]
        for x, y in self.points:
            # diagonal
            if (abs(px - x) != abs(py - y) or (px == x and py == y)):
                continue

            res += self.pointsCount[(px, y)] * self.pointsCount[(x, py)]

        return res
