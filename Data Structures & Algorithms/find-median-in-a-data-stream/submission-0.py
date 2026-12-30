class MedianFinder:

    def __init__(self):
        self.mx = []
        self.mn = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.mx, -num)

        if (self.mx and self.mn and -self.mx[0] > self.mn[0]):
            heapq.heappush(self.mn, -(heapq.heappop(self.mx)))

        if (len(self.mx) > len(self.mn) + 1):
            heapq.heappush(self.mn, -(heapq.heappop(self.mx)))
        if (len(self.mn) > len(self.mx) + 1):
            heapq.heappush(self.mx, -(heapq.heappop(self.mn)))

        print(self.mx, self.mn)
        

    def findMedian(self) -> float:
        if (len(self.mx) > len(self.mn)):
            return -self.mx[0]
        if (len(self.mn) > len(self.mx)):
            return self.mn[0]

        return (-self.mx[0] + self.mn[0]) / 2.0       
        