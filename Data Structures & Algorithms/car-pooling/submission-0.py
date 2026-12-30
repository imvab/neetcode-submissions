class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        state = [0] * 1000

        for n, i, j in trips:
            state[i] += n
            state[j] -= n

        people = 0
        for s in state:
            people += s
            if people > capacity:
                return False
        return True