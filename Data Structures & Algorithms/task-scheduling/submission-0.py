class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}

        for task in tasks:
            counts[task] = 1 + counts.get(task, 0)

        print(counts)
        
        maxHeap = [-count for count in counts.values()]
        heapq.heapify(maxHeap)

        time = 0

        q = deque()
        while maxHeap or q:
            time += 1

            if maxHeap:
                c = 1 + heapq.heappop(maxHeap)
                if c != 0:
                    q.append([c, time + n])

            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])

            print(maxHeap)
            print(q)
        return time
        