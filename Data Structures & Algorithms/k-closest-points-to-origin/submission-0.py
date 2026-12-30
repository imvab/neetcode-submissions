class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        d = {}

        for point in points:
            distance = math.sqrt(math.pow(abs(point[0] - 0), 2) + math.pow(abs(point[1] - 0), 2))
            if (distance in d.keys()):
                d[distance].append(point)
            else:
                d[distance] = [point]
            heapq.heappush(distances, distance)

        res = []
        for i in range(k):
            distance = heapq.heappop(distances)
            res.append(d[distance].pop())

        return res

        